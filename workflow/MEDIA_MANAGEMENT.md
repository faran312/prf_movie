# Media outside Git

Native `.fcproj`, `.scraft`, and `.pcraft` projects belong in Git, together with narration, workflows, subtitles, small artwork, and supporting tools. Movies, audio, archives, and other non-native files above 25 MiB stay local. Generated auto-saves, local configuration, locks, and caches are ignored too.

Each film owns `<film>/media/manifest.json`, listing its expected media using **workspace-relative paths**, file sizes, the relevant film/group, and native projects that reference each asset. Native PhotoCraft packages are self-contained; FilmCraft and SoundCraft use linked media. A project being present in Git does not mean all of its linked media is present.

Media remains in its existing film directories. This preserves the working native links. Do not move a film's media into a shared directory or manually rewrite native projects merely to make Git smaller. Manifest records and local status reports live with each film. Shared Branding and Reference assets have their own group manifests too. There is no combined root manifest. Paths remain workspace-relative so cross-film/shared dependencies and transfers stay unambiguous.

## Check this computer

Requires Python 3.10+; no extra Python packages are needed. Run from the workspace root:

```sh
python tools/media.py status --film Breeder_2026
python tools/media.py status --film Breeder_2026 --all
```

`status` prints problems and a summary; `--all` also lists files that are present. Both generate a local `<film>/media/STATUS.md` report, which is intentionally ignored by Git because each computer has different files.

| Status | Meaning |
| --- | --- |
| `PRESENT` | File exists at the expected path and matches the recorded size |
| `MISSING` | File needs to be copied to that path |
| `SIZE_MISMATCH` | File exists but differs in size; review the version |
| `HASH_MISMATCH` | A recorded checksum differs when checksum verification is enabled |
| `MISSING_PROJECT` | A native project expected by the manifest is absent |
| `EXTERNAL_REFERENCE` | A native linked asset is outside the workspace and needs review/relinking |

Missing required editing media, absent native projects, external references, or mismatched required assets return a nonzero status. Missing optional reference videos, deliveries, and archive packages are reported but do not prevent editing an otherwise complete project.

## Add or change media

```sh
python tools/media.py refresh --film Breeder_2026
```

Use `--film` with refresh, status, bundle, or restore to select one immediate film/group directory. A targeted refresh scans that directory only. Omit `--film` for all groups; status reads the per-group manifests without crawling movie folders. New film directories receive their own manifest on refresh.

This refreshes the inventory and the generated large-file section of `.gitignore`. It reads native project metadata without modifying projects. Review and commit manifest/ignore changes together with the corresponding project edit. Files already listed but missing locally remain in the manifest so a collaborator cannot accidentally erase the team's requirements. Remove obsolete manifest entries only after confirming that the team no longer needs them.

Optional checksum inventory and verification:

```sh
python tools/media.py refresh --film Breeder_2026 --hash
python tools/media.py status --film Breeder_2026 --verify-hashes
```

Hashing large movies takes longer. A default size-only check does not prove byte-for-byte equality; checksum verification is available only for entries with a recorded SHA-256.

## Collect large media in one exchange folder

To collect required local editing media without moving the originals:

```powershell
python tools/media.py bundle "E:\PRF-Movie-Media" --film Breeder_2026
```

The destination contains `media-manifest.json` and the same film-relative directory layout as the workspace. Copies are checksum-verified. Use `--include-optional` to include deliveries, references, and archive packages too; this can require substantially more space. A bundle inside this workspace must be under ignored `<film>/media/local/`, for example:

```sh
python tools/media.py bundle Breeder_2026/media/local/exchange --film Breeder_2026
```

Do not commit the bundle. Exchange it through your chosen drive or storage service. The tool does not upload or send files.

On the receiving computer, after cloning/pulling the Git repository:

```powershell
python tools/media.py restore "E:\PRF-Movie-Media" --film Breeder_2026
python tools/media.py status
```

`restore` uses the repository's current per-film manifests, copies only expected local media to the proper relative paths, and never overwrites a conflicting existing file. Review conflicts manually. Native projects are not edited by this tool; any necessary native relinking still follows the official app workflow.
