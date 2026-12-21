# Mandatory global rules

The owner requires the following rules for subsequent work across all film projects. Read them together with the relevant workflow and the user's latest instructions. Updating these rules does not itself authorize retrospective changes to approved projects or delivered videos.

## Project directories and auto-save cleanup

- Keep one main directory per film directly under the workspace root. Store that film's movie, script, VO, images, native projects, exports, and work log within its own directory. Shared workflows and common references remain global.
- Use `Movie/`, `Script/`, `Voice-Over/Raw/`, `Voice-Over/Final/`, `Images/`, and `Final/` as the standard film layout, with the native FilmCraft project and `WORK_LOG.md` at the film directory root. Preserve existing linked asset locations; changing the layout must not break project media references.
- Keep technical directories such as `Auto-Save/`, `exports/`, and VO managed-media/backups directories when needed. Remove only verified empty unused technical directories; do not pre-create unnecessary technical subfolders or wrap film directories in an extra `Films/` directory.
- Remove obsolete auto-save files only after verifying that the current native project is readable, saved more recently, and retains the approved work. Keep the latest recovery auto-save per project; do not delete a potentially active, newer, uniquely useful, or unverified recovery version merely because it is old.
- Preserve original media, approved project versions, manual backups, and final deliveries. Remove individual verified files within the intended project directory; do not blindly delete entire Auto-Save or Backups directories.

## FilmCraft editing and export

- Use the **official FilmCraft CLI** for all FilmCraft project edits and media exports. Do not manually rewrite `.fcproj` files or substitute an external editor, encoder, or remux tool for FilmCraft's final media workflow.
- Scripts may orchestrate CLI calls and perform read-only analysis. Ordinary filesystem operations to organize directories, copy source media, or move verified exports are allowed.
- Export or re-export video only when the user requests it. A request to inspect or adjust audio authorizes that work in the project; it does not authorize a video export.
- Verify the project identity, saved state, and latest manual edits before writing. Preserve original media and previous versions. Reopen the correct native project so the owner can review the changes in FilmCraft.

## Opening hook

Use the [PRF MOVIE hook](OPENING_HOOK.md) by default when creating or replacing an opening hook. Choose the action and dialogue from the current film. Keep the nine alternating letter cards, synchronized channel impacts and full PRF MOVIE hold up to the first narrated frame. Existing approved edits stay as saved until the owner requests a change.

The owner approved a **hook-only exception** for this pattern. The setup may run the full opening slot and the short action beats may run less than two seconds. The 8–10-second source gap is waived within the hook. The first narrated shot may return to the story after the full card. Log those boundaries. Keep the movie at normal speed. Apply the usual duration rule to that first narrated shot and both rules from there onward. Any further jumps during narration or across section joins need their own owner instruction.

## Movie footage selection

1. Target **2–4 seconds per selected movie excerpt**, with a **maximum finished duration of 4 seconds**. Check every excerpt individually, not just the average. Count slow motion, freezes, extensions, repetitions, and fades toward its visible duration.
2. The next excerpt's source IN must be **8–10 seconds after the previous excerpt's source OUT**: `8 <= next_source_in - previous_source_out <= 10` seconds.
3. Example: after selecting source `10:00–10:03`, start the next excerpt between source `10:11` and `10:13`. This is unused source-movie time, not a black or silent gap inserted into the edited timeline.
4. Outside the [Opening hook](#opening-hook) exception, apply both rules to VO coverage, original-film dialogue/action excerpts, Closing, and section joins in Main. Do not bypass the limits by splitting one continuous source passage, changing tracks, or repeating footage. Slow motion is permitted as described below, while preserving both limits.
5. Record source IN/OUT, source gap, timeline IN/OUT, finished duration, and playback speed. Use the actual rational frame rate; verify the resulting durations in seconds after quantizing boundaries to frames.
6. **Use normal speed by default. Never speed up movie footage.** Trim or reselect shots at 100% first. Only when the 8–10-second source gaps leave insufficient usable footage for the narration may you slow a shot, and only as much as needed. Apply picture retiming through FilmCraft CLI, preserving the approved VO's speed, pitch, and timing. The finished shot must still target 2–4 seconds and remain no longer than 4 seconds, including fades.
7. After retiming, recalculate the actual source OUT and the next source IN; the 8–10-second gap is still measured in source-movie time, not stretched timeline time. Record the speed and resulting duration, and review the motion for readability and distracting stutter. If more coverage is still required, add further compliant excerpts. Keep original dialogue/action cues intelligible and within the duration limit; do not automatically slow linked film audio. Historical examples or continuity advice do not authorize violations of these rules.
8. Verify compliance during each section review and again in final Main order before accepting the edit. Changes or exceptions require an explicit user instruction; the AI must not silently make an exception.

## Script writing and narration style

- Before writing or revising narration, read [SCRIPT_WRITING_WORKFLOW.md](SCRIPT_WRITING_WORKFLOW.md), [PRF_NARRATION_STYLE.md](PRF_NARRATION_STYLE.md), and their relevant source references. Write in Indonesian using the owner's supplied/approved PRF Movie narration as the primary voice evidence.
- Ground events, character details, dialogue, and reveal order in verified film evidence. Supporting IQ7 references may inform storytelling/editing patterns; do not copy another channel's persona, branding, or jokes.
- Use scene-specific explanation, natural spoken rhythm, motivated commentary, and the owner's established opening/closing style. Do not simulate naturalness by inserting errors, forced slang, or repetitive catchphrases. Keep review claims accurate.
- A script-writing request authorizes the requested text work, not VO generation, video editing, export, or publishing. Preserve approved drafts and keep technical notes separate from spoken narration.

## Voice-over and quality settings

- For SoundCraft VO sessions, use native SoundCraft commands as described in [VOICE_OVER_WORKFLOW.md](VOICE_OVER_WORKFLOW.md). The FilmCraft CLI requirement still applies to edits and exports performed in FilmCraft.
- Preserve approved words, natural pitch, timing, and mix unless the user requests a change. Measure loudness and peaks, and check for clipping when changing levels.
- Resolution, bitrate, file-size limits, and export destinations follow the user's instructions for the specific deliverable. One film's export specifications are not global defaults for every film.
- Distinguish technical verification, sampled visual inspection, and full audiovisual review. Report only checks that were actually performed.

## Per-film media inventory and Git collaboration

- Store each film's media inventory in `<film>/media/manifest.json` and its ignored machine-specific availability report in `<film>/media/STATUS.md`. Shared asset groups own separate inventories. Do not maintain a combined root manifest.
- Use `python tools/media.py refresh --film FILM_DIRECTORY` after media changes and `status --film FILM_DIRECTORY` before opening a shared project. Keep workspace-relative paths and preserve native project links. See [the media guide](MEDIA_MANAGEMENT.md).
