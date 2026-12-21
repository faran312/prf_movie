# PRF Movie workspace

Open the directory of the film being worked on. Each film has its own directory directly under this root; film projects are not grouped into a shared `Films/` directory.

| Film directory | Native project / current entry point |
| --- | --- |
| [Breeder_2026](Breeder_2026/) | `Breeder 2026.fcproj`; [work log](Breeder_2026/WORK_LOG.md); [final deliveries](Breeder_2026/Final/) |
| [Other_Mommy_2026](Other_Mommy_2026/) | [script](Other_Mommy_2026/Script/); [work log](Other_Mommy_2026/WORK_LOG.md) |
| [The_Sacrifice_Game](The_Sacrifice_Game/) | `The Sacrifice Game.fcproj`; [work log](The_Sacrifice_Game/WORK_LOG.md); [final deliveries directory](The_Sacrifice_Game/Final/) |

## Standard layout inside each film

```text
<Film>/
  Movie/              Source movie, subtitles, and existing linked source assets
  Script/             Narration script, cue sheets, and project-specific reports
  Voice-Over/
    Raw/              Original recordings
    Final/            Approved VO masters
    <session>.scraft  Native SoundCraft session, when created
  Images/             Illustrations and thumbnail assets
  Final/              Delivered videos and thumbnails
  <Film>.fcproj       Native FilmCraft project, when created
  WORK_LOG.md         Current project state and decisions
```

`Auto-Save/`, `Voice-Over/Audio Files/`, `Backups/`, and `exports/` are kept when they contain recovery files, linked media, staging work, or a requested handoff. Do not create unused technical subdirectories in advance. Preserve existing linked media paths when organizing a project.

## Shared workspace resources

- [AGENTS.md](AGENTS.md): required AI instructions.
- [workflow](workflow/README.md): central workflows and mandatory rules.
- [PRF MOVIE opening hook](workflow/OPENING_HOOK.md) with a [reusable FilmCraft starter](Branding/Hook/PRF%20Movie%20Hook.fcproj).
- [Reference](Reference/): shared narration and editing references.
- [Branding](Branding/README.md): channel banner, latest delivery, editable project, source assets, and archived versions.
- [Workspace reports](Reference/Workspace/Reports/): cleanup and organization records.

Keep film-specific work in its own film directory. Shared resources stay outside film projects.

## Git and collaboration

Native project files, scripts, and small assets are versioned. Heavy media stays in its existing film directories and is listed in its own `<film>/media/manifest.json` (see the [media guide](workflow/MEDIA_MANAGEMENT.md)). Read [COLLABORATION.md](COLLABORATION.md) for Git setup and the team workflow, and [workflow/MEDIA_MANAGEMENT.md](workflow/MEDIA_MANAGEMENT.md) for checking missing files and collecting/restoring a separate media bundle.

```sh
python tools/media.py status --film Breeder_2026
python tools/media.py status --film Breeder_2026 --all
```
