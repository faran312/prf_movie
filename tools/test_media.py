"""Isolated tests for media inventory and safe exchange; no real project changes."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import media


class MediaTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='prf-media-test-')
        self.root = Path(self.temp.name) / 'repo'
        self.root.mkdir()
        (self.root / '.gitignore').write_text('# BEGIN GENERATED LARGE FILES\n# END GENERATED LARGE FILES\n')
        self.movie = self.root / 'Film' / 'Movie' / 'A [1080p].mp4'
        self.movie.parent.mkdir(parents=True)
        self.movie.write_bytes(b'original movie bytes')
        self.project = self.root / 'Film' / 'Film.fcproj'
        self.project.write_text(json.dumps({'path': 'Movie/A [1080p].mp4'}))

    def tearDown(self):
        self.temp.cleanup()

    def quiet(self, function, *args, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            return function(*args, **kwargs)

    def test_native_dependency_and_missing_media_survive_refresh(self):
        manifest = media.refresh(self.root)
        self.assertEqual(manifest['projects'][0]['dependencies'], ['Film/Movie/A [1080p].mp4'])
        entry = manifest['files'][0]
        self.assertTrue(entry['required_for_editing'])
        original_project = self.project.read_bytes()
        self.movie.unlink()
        self.assertEqual(self.quiet(media.status, self.root), 1)
        refreshed = media.refresh(self.root)
        self.assertEqual(refreshed['files'][0]['path'], entry['path'])
        self.assertEqual(self.project.read_bytes(), original_project)

    def test_size_and_hash_mismatch_are_distinct(self):
        entry = media.refresh(self.root, True)['files'][0]
        self.movie.write_bytes(b'X' * entry['bytes'])
        self.assertEqual(media.asset_state(self.root, entry), 'PRESENT')
        self.assertEqual(media.asset_state(self.root, entry, True), 'HASH_MISMATCH')
        self.movie.write_bytes(b'x')
        self.assertEqual(media.asset_state(self.root, entry), 'SIZE_MISMATCH')

    def test_per_film_manifests_and_targeted_refresh(self):
        other = self.root / 'Other' / 'Movie' / 'B.mp4'
        other.parent.mkdir(parents=True)
        other.write_bytes(b'other movie')
        media.refresh(self.root)
        self.assertFalse((self.root / 'media/manifest.json').exists())
        other_manifest = self.root / 'Other/media/manifest.json'
        before = other_manifest.read_bytes()
        film = media.load_manifest(self.root, 'Film')
        self.assertEqual(len(film['files']), 1)
        self.movie.unlink()
        media.refresh(self.root, film='Film')
        self.assertEqual(other_manifest.read_bytes(), before)
        self.assertEqual(self.quiet(media.status, self.root, film='Film'), 1)
        self.assertEqual(self.quiet(media.status, self.root, film='Other'), 0)
        bundle = Path(self.temp.name) / 'one-film'
        self.quiet(media.exchange, self.root, bundle, film='Other')
        self.assertTrue((bundle / 'Other/Movie/B.mp4').exists())
        self.assertFalse((bundle / 'Film').exists())

    def test_legacy_migration_retains_missing_entries(self):
        original = media.refresh(self.root)
        media.save_json(self.root / 'media/manifest.json', original)
        (self.root / 'Film/media/manifest.json').unlink()
        self.movie.unlink()
        media.refresh(self.root)
        migrated = json.loads((self.root / 'Film/media/manifest.json').read_text())
        self.assertEqual(migrated['files'], original['files'])

    def test_bundle_restore_preserves_paths_and_never_overwrites_conflict(self):
        media.refresh(self.root, True)
        bundle = Path(self.temp.name) / 'bundle'
        self.assertEqual(self.quiet(media.exchange, self.root, bundle), 0)
        original = self.movie.read_bytes()
        self.movie.unlink()
        self.assertEqual(self.quiet(media.exchange, self.root, bundle, True), 0)
        self.assertEqual(self.movie.read_bytes(), original)
        self.movie.write_bytes(b'new local edit')
        self.assertEqual(self.quiet(media.exchange, self.root, bundle, True), 1)
        self.assertEqual(self.movie.read_bytes(), b'new local edit')

    def test_unsafe_paths_and_unignored_in_workspace_bundle_are_rejected(self):
        media.refresh(self.root)
        for path in ['../escape.wav', '/absolute.wav', 'C:/outside.wav', 'file.wav:stream', 'a\\b.wav']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                media.safe_path(self.root, path)
        with self.assertRaises(ValueError):
            media.exchange(self.root, self.root / 'unignored-bundle')

    def test_linked_destination_is_rejected(self):
        target = Path(self.temp.name) / 'outside'
        target.mkdir()
        link = self.root / 'linked'
        try:
            link.symlink_to(target, target_is_directory=True)
        except OSError:
            self.skipTest('Symlink creation unavailable on this Windows account')
        with self.assertRaises(ValueError):
            media.safe_path(self.root, 'linked/file.wav')

    def test_native_project_is_not_inventory_media_and_large_other_file_is_ignored(self):
        large = self.root / 'Film' / 'large [asset].bin'
        with large.open('wb') as f:
            f.truncate(media.LARGE_BYTES + 1)
        manifest = media.refresh(self.root)
        self.assertFalse(any(x['path'].endswith('.fcproj') for x in manifest['files']))
        self.assertIn('/Film/large\\ \\[asset\\].bin', (self.root / '.gitignore').read_text())


if __name__ == '__main__':
    unittest.main()
