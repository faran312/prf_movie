#!/usr/bin/env python3
"""Track local media requirements without changing native projects. Python 3.10+."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MEDIA_EXTS = {
    '.mp4', '.mkv', '.mov', '.avi', '.webm', '.m4v', '.mpg', '.mpeg', '.mts',
    '.m2ts', '.mxf', '.wav', '.wave', '.m4a', '.mp3', '.aac', '.flac', '.aif',
    '.aiff', '.ogg', '.opus', '.zip', '.rar', '.7z', '.tar', '.gz',
}
IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.webp', '.tif', '.tiff', '.exr', '.bmp'}
NATIVE_EXTS = {'.fcproj', '.scraft', '.pcraft'}
SKIP_DIRS = {'.git', '.codex', '.agents', '.aws', '.tools', '.venv', 'venv',
             'node_modules', '__pycache__', '.cache', 'Auto-Save'}
LARGE_BYTES = 25 * 1024 * 1024


def is_link(path: Path) -> bool:
    return path.is_symlink() or bool(getattr(path, 'is_junction', lambda: False)())


def safe_path(root: Path, relative: str) -> Path:
    """Reject traversal, absolute paths, and links, including existing parents."""
    if '\\' in relative or ':' in relative or PureWindowsPath(relative).drive:
        raise ValueError(f'Not a portable relative path: {relative}')
    rel = PurePosixPath(relative)
    if rel.is_absolute() or '..' in rel.parts or not rel.parts:
        raise ValueError(f'Unsafe relative path: {relative}')
    if is_link(root):
        raise ValueError('Media root cannot be a link')
    root = root.resolve()
    current = root
    for part in rel.parts:
        current /= part
        if is_link(current):
            raise ValueError(f'Links are not allowed in media paths: {relative}')
    if not current.resolve().is_relative_to(root):
        raise ValueError(f'Path escapes workspace: {relative}')
    return current


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def save_json(path: Path, value: object) -> None:
    text = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding='utf-8-sig') != text:
        path.write_text(text, encoding='utf-8')


def workspace_files(root: Path):
    for base, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS
                         and not is_link(Path(base) / d)
                         and (Path(base) / d).parts[-2:] != ('media', 'local'))
        for name in sorted(names):
            p = Path(base) / name
            if not is_link(p) and not name.startswith('._'):
                yield p


def path_values(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key.lower() in {'path', 'file_path', 'source_path', 'filename'} and isinstance(child, str):
                yield child
            else:
                yield from path_values(child)
    elif isinstance(value, list):
        for child in value:
            yield from path_values(child)


def manifest_paths(root: Path):
    # Only inspect immediate groups: never recursively crawl thousands of movies.
    for group in sorted(root.iterdir()):
        if group.is_dir() and not is_link(group) and group.name not in SKIP_DIRS:
            path = group / 'media' / 'manifest.json'
            if path.is_file():
                yield path


def load_manifest(root: Path, film: str | None = None) -> dict:
    result = {'schema_version': 2, 'large_file_threshold_bytes': LARGE_BYTES,
              'policy': 'Per-group manifests; paths are workspace-relative.',
              'projects': [], 'files': [], 'external_references': []}
    if film is not None:
        paths = [safe_path(root, film) / 'media' / 'manifest.json']
    else:
        paths = list(manifest_paths(root))
    # Read the old inventory only during migration; new inventories take priority.
    legacy = root / 'media' / 'manifest.json'
    if legacy.exists():
        paths.insert(0, legacy)
    inventories = [json.loads(path.read_text(encoding='utf-8-sig')) for path in paths if path.exists()]
    for key in ('projects', 'files', 'external_references'):
        indexed = {}
        for data in inventories:
            for entry in data.get(key, []):
                owner = entry.get('project', entry.get('path', '')).split('/')[0]
                if film is None or owner == film:
                    indexed[(entry.get('project'), entry['path'])] = entry
        result[key] = sorted(indexed.values(), key=lambda x: (x.get('project', ''), x['path']))
    return result


def save_manifests(root: Path, manifest: dict) -> None:
    groups = {p.parent.parent.name for p in manifest_paths(root)}
    groups.update(x['path'].split('/')[0] for x in manifest['files'] + manifest['projects'])
    # Include empty/new film directories, even before any media is supplied.
    groups.update(p.name for p in root.iterdir() if p.is_dir() and not is_link(p)
                  and p.name not in SKIP_DIRS and any((p / n).is_dir() for n in ('Movie', 'Script', 'Voice-Over')))
    for group in sorted(groups):
        scoped = {k: v for k, v in manifest.items() if k not in ('files', 'projects', 'external_references')}
        scoped.update(schema_version=2, group=group, path_base='workspace-root')
        for key in ('files', 'projects', 'external_references'):
            scoped[key] = [x for x in manifest[key]
                           if x.get('project', x['path']).split('/')[0] == group]
        save_json(safe_path(root, group) / 'media' / 'manifest.json', scoped)


def refresh(root: Path, with_hashes: bool = False, film: str | None = None) -> dict:
    previous = load_manifest(root)
    entries = {x['path']: dict(x) for x in previous.get('files', [])}
    files = list(workspace_files(safe_path(root, film) if film else root))
    projects = [x for x in previous.get('projects', [])
                if (film and x['path'].split('/')[0] != film) or not safe_path(root, x['path']).exists()]
    external = [x for x in previous.get('external_references', []) if film and x['project'].split('/')[0] != film]
    dependencies = {}
    for p in files:
        if p.suffix.lower() not in NATIVE_EXTS:
            continue
        rel = p.relative_to(root).as_posix()
        project = {'path': rel, 'bytes': p.stat().st_size, 'dependencies': []}
        if p.suffix.lower() == '.pcraft' and zipfile.is_zipfile(p):
            project['media_storage'] = 'embedded native package'
        else:
            project['media_storage'] = 'linked'
            data = json.loads(p.read_text(encoding='utf-8-sig'))
            for raw in path_values(data):
                if Path(raw).suffix.lower() not in MEDIA_EXTS | IMAGE_EXTS:
                    continue
                normalized = raw.replace('\\', '/')
                if PureWindowsPath(raw).is_absolute() and os.name != 'nt':
                    external.append({'project': rel, 'path': raw})
                    continue
                candidate = Path(normalized)
                candidate = candidate if candidate.is_absolute() else p.parent / candidate
                candidate = candidate.resolve()
                if not candidate.is_relative_to(root.resolve()):
                    external.append({'project': rel, 'path': raw})
                    continue
                dep = candidate.relative_to(root.resolve()).as_posix()
                safe_path(root, dep)
                dependencies.setdefault(dep, set()).add(rel)
                project['dependencies'].append(dep)
        project['dependencies'] = sorted(set(project['dependencies']))
        projects.append(project)
    for p in files:
        rel = p.relative_to(root).as_posix()
        suffix, size = p.suffix.lower(), p.stat().st_size
        if suffix in NATIVE_EXTS:
            continue
        local = suffix in MEDIA_EXTS or size > LARGE_BYTES
        if not local and rel not in dependencies:
            continue
        parts = PurePosixPath(rel).parts
        if 'Final' in parts and 'Voice-Over' not in parts:
            role = 'delivery'
        elif parts[0] == 'Reference':
            role = 'reference'
        elif 'Movie' in parts:
            role = 'source movie/media'
        elif 'Voice-Over' in parts:
            role = 'voice-over media'
        else:
            role = 'asset/archive'
        old = entries.get(rel, {})
        entry = {'path': rel, 'bytes': size, 'group': parts[0], 'role': role,
                 'local_only': local, 'required_by': sorted(dependencies.get(rel, [])),
                 'required_for_editing': bool(dependencies.get(rel)) or role == 'source movie/media'}
        if with_hashes or old.get('sha256'):
            entry['sha256'] = digest(p)
        entries[rel] = entry
    for rel, required_by in dependencies.items():
        if rel not in entries:
            entries[rel] = {'path': rel, 'bytes': None, 'group': PurePosixPath(rel).parts[0],
                            'role': 'missing linked media', 'local_only': Path(rel).suffix.lower() in MEDIA_EXTS,
                            'required_for_editing': True, 'required_by': sorted(required_by)}
        else:
            entries[rel]['required_by'] = sorted(required_by)
            entries[rel]['required_for_editing'] = True
    # Retain absent previously inventoried files so a collaborator cannot erase missing requirements.
    for rel in entries:
        safe_path(root, rel)
    manifest = {'schema_version': 1, 'large_file_threshold_bytes': LARGE_BYTES,
                'policy': 'Native projects in Git; local media restored at these exact workspace-relative paths.',
                'projects': sorted(projects, key=lambda x: x['path']),
                'files': [entries[k] for k in sorted(entries)],
                'external_references': sorted(external, key=lambda x: (x['project'], x['path']))}
    save_manifests(root, manifest)
    ignore = root / '.gitignore'
    text = ignore.read_text(encoding='utf-8')
    begin, end = '# BEGIN GENERATED LARGE FILES', '# END GENERATED LARGE FILES'
    oversized = [x['path'] for x in manifest['files'] if x.get('local_only')
                 and x.get('bytes') is not None and x['bytes'] > LARGE_BYTES
                 and Path(x['path']).suffix.lower() not in MEDIA_EXTS]
    def pattern(path):
        return '/' + ''.join('\\' + c if c in '*?[]\\' else c for c in path).replace(' ', '\\ ')
    block = begin + '\n' + '\n'.join(pattern(x) for x in oversized)
    block += ('\n' if oversized else '') + end
    if begin not in text or end not in text:
        raise ValueError('Missing generated-large-files markers in .gitignore')
    text = text.split(begin)[0] + block + text.split(end, 1)[1]
    ignore.write_text(text, encoding='utf-8')
    return manifest


def asset_state(root: Path, entry: dict, verify_hashes: bool = False) -> str:
    path = safe_path(root, entry['path'])
    if not path.is_file():
        return 'MISSING'
    if entry.get('bytes') is not None and path.stat().st_size != entry['bytes']:
        return 'SIZE_MISMATCH'
    if verify_hashes and entry.get('sha256') and digest(path) != entry['sha256']:
        return 'HASH_MISMATCH'
    return 'PRESENT'


def status(root: Path, all_files: bool = False, verify_hashes: bool = False, film: str | None = None) -> int:
    manifest = load_manifest(root, film)
    rows = [(x, asset_state(root, x, verify_hashes)) for x in manifest['files']]
    problems = sum(state != 'PRESENT' and x['required_for_editing'] for x, state in rows)
    missing_projects = [x['path'] for x in manifest['projects'] if not safe_path(root, x['path']).is_file()]
    lines = ['# Local media status', '', 'Machine-specific; regenerate after cloning or copying media.', '',
             '| Status | Needed for editing | Storage | File |', '| --- | --- | --- | --- |']
    for x, state in rows:
        required = 'yes' if x['required_for_editing'] else 'optional'
        storage = 'outside Git' if x['local_only'] else 'Git asset'
        lines.append(f"| {state} | {required} | {storage} | `{x['path']}` |")
        if all_files or state != 'PRESENT':
            print(f"{state:14} {required:8} {x['path']}")
    lines += ['', f'Required media problems: {problems}. Missing native projects: {len(missing_projects)}.', '']
    for project in missing_projects:
        print('MISSING_PROJECT', project)
    for entry in manifest.get('external_references', []):
        print('EXTERNAL_REFERENCE', entry['project'], entry['path'])
    for manifest_path in ([safe_path(root, film) / 'media' / 'manifest.json'] if film else manifest_paths(root)):
        group = manifest_path.parent.parent.name
        group_rows = [(x, state) for x, state in rows if x['path'].split('/')[0] == group]
        report = lines[:6] + [f"| {state} | {'yes' if x['required_for_editing'] else 'optional'} | {'outside Git' if x['local_only'] else 'Git asset'} | `{x['path']}` |" for x, state in group_rows]
        report += ['', 'Missing projects: ' + str(sum(p.split('/')[0] == group for p in missing_projects)), '']
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        (manifest_path.parent / 'STATUS.md').write_text('\n'.join(report), encoding='utf-8')
    print(f"Media present: {sum(s == 'PRESENT' for _, s in rows)}/{len(rows)}; "
          f"required problems: {problems}; native projects: {len(manifest['projects']) - len(missing_projects)}/{len(manifest['projects'])}.")
    return int(bool(problems or missing_projects or manifest.get('external_references')))


def exchange(root: Path, bundle: Path, restore: bool = False, include_optional: bool = False, film: str | None = None) -> int:
    manifest = load_manifest(root, film)
    bundle = bundle.absolute()
    for ancestor in (bundle, *bundle.parents):
        if is_link(ancestor):
            raise ValueError('Bundle directory cannot contain links')
    bundle = bundle.resolve()
    if bundle == root.resolve() or root.resolve().is_relative_to(bundle):
        raise ValueError('Bundle directory must be separate from the workspace or inside ignored <film>/media/local/.')
    if bundle.is_relative_to(root.resolve()):
        parts = bundle.relative_to(root.resolve()).parts
        if len(parts) < 3 or parts[1:3] != ('media', 'local') or not (root / parts[0]).is_dir():
            raise ValueError('An in-workspace bundle must be inside ignored <film>/media/local/.')
    if is_link(bundle):
        raise ValueError('Bundle directory cannot be a link')
    copied, conflicts = 0, 0
    for entry in manifest['files']:
        if not entry['local_only'] or (not include_optional and not entry['required_for_editing']):
            continue
        workspace_path = safe_path(root, entry['path'])
        bundle_path = safe_path(bundle, entry['path'])
        source, target = (bundle_path, workspace_path) if restore else (workspace_path, bundle_path)
        source_root = bundle if restore else root
        state = asset_state(source_root, entry, True)
        if state != 'PRESENT':
            print(state, source)
            conflicts += 1
            continue
        if target.exists():
            if target.is_file() and target.stat().st_size == source.stat().st_size and digest(target) == digest(source):
                continue
            print('CONFLICT (not overwritten)', target)
            conflicts += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        if digest(target) != digest(source):
            raise ValueError(f'Copy verification failed: {target}')
        copied += 1
    if not restore:
        save_json(bundle / 'media-manifest.json', manifest)
    print(f'Copied: {copied}; missing/conflicting files: {conflicts}. Native projects were not edited.')
    return int(bool(conflicts))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='Workspace root (primarily for testing).')
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('refresh', help='Update inventory and ignore rules; retain missing requirements.')
    p.add_argument('--hash', action='store_true', help='Hash media too; can take time for large movies.')
    p = sub.add_parser('status', help='Check this computer against the committed manifest.')
    p.add_argument('--all', action='store_true', help='Show PRESENT files as well as problems.')
    p.add_argument('--verify-hashes', action='store_true')
    for command in ['bundle', 'restore']:
        p = sub.add_parser(command, help='Copy local media preserving project paths; never overwrite conflicts.')
        p.add_argument('directory', type=Path)
        p.add_argument('--include-optional', action='store_true', help='Include deliveries, references, and archives too.')
    for p in sub.choices.values():
        p.add_argument('--film', help='Immediate film/group directory; scan/check/transfer only this group.')
    args = parser.parse_args()
    root = args.root.resolve()
    if args.film and (len(PurePosixPath(args.film).parts) != 1
                      or not safe_path(root, args.film).is_dir()
                      or args.film in SKIP_DIRS | {'media', 'tools', 'workflow'}):
        raise ValueError('Choose an existing immediate film/group directory.')
    if args.command != 'refresh' and args.film and not (safe_path(root, args.film) / 'media' / 'manifest.json').exists():
        raise ValueError('No manifest for this film; run refresh --film first.')
    if args.command == 'refresh':
        result = refresh(root, args.hash, args.film)
        print(f"Manifest: {len(result['files'])} files, {len(result['projects'])} native projects.")
        return status(root, film=args.film)
    if args.command == 'status':
        return status(root, args.all, args.verify_hashes, args.film)
    return exchange(root, args.directory, args.command == 'restore', args.include_optional, args.film)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        raise SystemExit(2)
