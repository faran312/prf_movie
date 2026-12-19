# Collaborating on PRF Movie

## What Git contains

- Working FilmCraft `.fcproj`, SoundCraft `.scraft`, and PhotoCraft `.pcraft` projects, including deliberately archived native versions.
- Scripts, workflows, subtitles, project notes, small artwork/assets, tools, and each film's `media/manifest.json`.
- No original movies, large audio, rendered videos, compressed media packages, generated auto-saves, credentials, or machine-specific configuration.

`.gitattributes` preserves native project bytes and disables unsafe automatic merges of their internals. Coordinate so only one person edits a particular native project at a time. If a native project conflicts, preserve both versions and resolve through its official application/CLI; do not hand-merge project JSON or ZIP internals.

## First setup and sharing

Git uses branch `main`. The owner supplied `https://github.com/faran312/prf_movie.git` as `origin` and authorized the initial commit/push. Use your own real Git identity for subsequent commits.

Use a normally installed Git, or the official portable Git prepared on the owner's Windows machine:

```powershell
& "$env:LOCALAPPDATA\Programs\PRF-Git\cmd\git.exe" status
```

If `git` is not yet on PATH, substitute that full executable path in commands below. Each collaborator needs their own Git installation and Python 3.10+ for the media helper.

For a new clone, use `git clone https://github.com/faran312/prf_movie.git`. Configure your real commit identity if needed; the original workspace already has `origin` configured. The following commands describe first-time setup only:

```sh
git config user.name "YOUR NAME"
git config user.email "YOUR COMMIT EMAIL"
git status
git diff --cached --stat
git commit -m "Initialize PRF Movie workspace"
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Repository: [faran312/prf_movie](https://github.com/faran312/prf_movie). Large media must be transferred separately; cloning only retrieves the versioned files.

## Daily workflow

1. Save your native session before switching versions. Run `git status`; commit or otherwise preserve your current work before pulling.
2. Pull the team's committed changes: `git pull --ff-only`.
3. Run `python tools/media.py status --film Breeder_2026`. Copy/restore missing media before opening and editing the native project.
4. Follow [AGENTS.md](AGENTS.md) and the [global workflows](workflow/README.md). Edit/export FilmCraft media only through the official FilmCraft CLI; video export still requires the owner's request.
5. Save the native project, verify its links, and update its work log. If media requirements changed, run `python tools/media.py refresh --film Breeder_2026`.
6. Review `git status` and `git diff --stat`, add the intended project/script/manifest changes, commit, then push. Transfer new large media separately as described in [workflow/MEDIA_MANAGEMENT.md](workflow/MEDIA_MANAGEMENT.md).

Work on a branch when appropriate. Agree who owns the next change to a shared native project before making conflicting edits. Git sharing does not transfer ignored media: use the manifest and media bundle instead of assuming a clone is immediately media-complete.

## Before committing new assets

Run `python tools/media.py refresh --film Breeder_2026` after adding files so newly introduced non-native files above 25 MiB receive explicit ignore entries. Review the staged sizes. Native projects remain intentionally versioned; if a native project becomes unusually large, discuss a suitable sharing strategy before publishing it rather than silently dropping it from version control.

Each film/group owns its manifest and ignored local status report. Substitute the current film directory for `Breeder_2026`; omit `--film` to process all groups. No combined root manifest is maintained.
