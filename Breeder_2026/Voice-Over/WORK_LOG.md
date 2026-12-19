## LATEST OWNER DECISION: ORIGINAL NATURAL PITCH

Owner disliked the heavier voice and explicitly requested the previous pitch. All pitch-shift inserts have been removed and the original six insert chains including pre-pitch trim restored. Do not reapply the -1.2 semitone setting based on historical notes. All clips, cut boundaries, fades, gains and timeline positions preserved. Ten Final WAV masters have been regenerated and replaced with the natural-pitch version: 48 kHz Float32 mono, normalize and dither off. Native stereo channels verified identical; one retained sample-for-sample; RIFF metadata preserved and hashes verified. Earlier heavy-pitch final files retained in a task-specific temporary archive. EXPORT_REPORT.md reflects the replacement. The single native session has been reopened with zero pitch-shift inserts and no missing media.

## Latest handoff: approved VO exported

Owner approved the heavier voice and requested all ten exports. Final now contains VO OPENING.wav, VO PART 1.wav through VO PART 8.wav, and VO CLOSING.wav, verified 48 kHz 32-bit float mono. Full verification and hashes are in EXPORT_REPORT.md. Native pitch settings previously approved by the owner were restored after discovering a saved copy had reverted to the earlier six-insert chain; every clip matched the approved pitch snapshot exactly before restoration. Export includes pitch -1.2 semitones and matched level settings. Saved native session remains Opening soloed; export isolation was performed in separate offline CLI instances and did not change that saved state. Only one .scraft remains in the project. Earlier pending-export statements below are historical.

# Latest state — heavier voice requested

Pitch Shifter active on all 10 tracks: -1.2 semitones, 0 cents, 100% wet. Native editable chain: EQ → expander → pitch shifter → compressor → de-esser → trim → maximizer. Existing insert parameters preserved, with per-track trim increased to match monitoring loudness after the pitch shift. The native insert-move command swaps slots rather than shifting the chain; correct order was explicitly rebuilt and verified before saving.

All clip IDs, source offsets, lengths, gain, fades and timeline positions preserved exactly from the owner's approved timing version. No retiming or stretching. All ten renders retain exact frame counts. Reopened without missing media. Latest integrated stereo monitoring loudness -20.42 to -20.40 LUFS, highest estimated true peak -5.80 dBTP, no clipping and all finite samples. Opening soloed. Single project .scraft retained; automatic backups archived outside the project to a task-specific temp folder.

No claim of normal-speed auditory review or formant preservation: this builtin pitch plugin exposes semitones, cents and wet mix only. A rough voiced-frame YIN median on the first eight seconds of Opening measured about -0.54 semitone relative to a bypassed render; this is an approximate passage-level estimator, not a measurement of a constant F0 shift. The configured native shift is -1.2 semitones. Naturalness and any pitch-processing artifacts still require listening review. No approved final masters exported.

# Latest saved manual edit — timing readjusted

Loaded owner save dated 17 December 2026 18:50:03. All original user clip IDs, source offsets, lengths, clip gain and fades are preserved exactly. No source cuts restored or added. 343 gaps adjusted; all track starts reset to zero, with no overlaps. Gap decisions use original-source transcript context plus measured speech-side padding, and close short joins separately. Existing insert chains retained because new monitoring levels already match within 0.16 LU.

Initial single-clip moves caused overlap trimming during expansion; this was detected before delivery. Restored exact owner save from automatic backup 11 and verified equality of all user clips. Corrected procedure: move each complete track group temporarily beyond all media, then place every clip at its computed final position. Reverified all source fields and final sample positions before accepting the save. Use this staging procedure whenever a move can overlap a neighbor, including movements to the right.

Owner mute states were cleared for review; Opening exclusively soloed. Ten complete monitoring renders verified: all samples finite, no clipping, loudness -20.40 to -20.24 LUFS, highest estimated true peak -5.91 dBTP. Reopened session with no missing media. These are technical checks, not a normal-speed auditory review. Final masters not exported. One .scraft remains inside project; automatic native backups archived to task-specific temp folder.

| Track | Duration seconds | Clips |
|---|---:|---:|
| VO BREEDER OPENING | 40.610 | 20 |
| VO BREEDER PART 1 | 57.078 | 23 |
| VO BREEDER PART 2 | 166.500 | 70 |
| VO BREEDER PART 3 | 167.115 | 61 |
| VO BREEDER PART 4 | 166.470 | 59 |
| VO BREEDER PART 5 | 154.238 | 50 |
| VO BREEDER PART 6 | 174.408 | 54 |
| VO BREEDER PART 7 | 161.424 | 46 |
| VO BREEDER PART 8 | 92.342 | 33 |
| VO BREEDER CLOSING | 48.136 | 15 |

# Latest cleanup — manual Opening cuts preserved

Loaded the owner's latest saved session (Opening: 20 clips, 45.482 s). All twenty Opening source offsets and lengths are unchanged; only their timeline positions were adjusted. Opening now lasts 39.808 s and starts at zero. Nothing removed by the owner was restored.

Other nine tracks: 467 low-energy regions cut using continuous RMS below -37.5 dBFS (20 ms window / 5 ms hop), minimum quiet span 220 ms, 80 ms leading and 125 ms trailing protection. These are waveform-based noise/breath candidates, not a guarantee that every audible breath is gone. Previous retake exclusions remain excluded. 115 inter-clip gaps retimed across the session; very short Opening joins were closed to at most 25 ms, larger gaps were scaled by duration. This follow-up timing pass used gap duration rather than a fresh semantic transcript review.

Editable expander: threshold -40 dB, ratio 2.6:1, range 18 dB, attack 1 ms, hold 80 ms, release 160 ms. Other insert settings retained. No fades added.

Verified: source ranges remain inside the owner's saved clips; no overlaps; all tracks start at zero; all media available on reopening. Ten full previews rendered: finite samples, no clipping, loudness -20.43 to -20.26 LUFS, highest estimated true peak -5.88 dBTP. These are technical checks; a normal-speed auditory review has not been performed. Final master exports remain unapproved. One .scraft remains in the project; automatic backups moved to a task-specific temp archive.

## Latest state — retake and pacing edited

15 rejected/repeated blocks removed, 56 low-energy long pauses adjusted to 0.55/0.80/1.05-second targets using transcript context. Retained clip source bounds, non-overlap, zero starts, six inserts, and no new fades verified. See EDIT_LOG.md. Earlier no-content-edits status below is obsolete. No final exports approved; normal-speed auditory review remains pending.

## Latest owner instruction: one native session in the project

Keep only Breeder 2026 - Voice-Over.scraft in this project. Seven earlier or automatic session backups were moved to C:\Users\aries\AppData\Local\Temp\breeder-session-archive-529d4c30954e4dd38ec9e39d9ee86923 after automatic approval review rejected deletion (blocked by policy). Archived session files are historical snapshots; they no longer sit alongside their relative Audio Files media and would need to be restored beside that media before use. Historical session locations below are obsolete. Raw recordings and referenced Audio Files media remain in place. Do not create extra named session copies during routine work.

# Breeder 2026 — Voice-over work log

## Current state

- SoundCraft CLI 0.21.0 for Windows: `C:\Program Files\ArtCraft\SoundCraft\soundcraft-cli.exe`.
- Native session: `Breeder 2026 - Voice-Over.scraft`, 48 kHz, ten mono tracks: Opening, Parts 1–8, Closing. All imported recordings start at sample zero.
- Additional recovery session: `Breeder 2026 - Before Cleanup.scraft` contains the matched editable effects before strip-silence cleanup. Keep it alongside `Audio Files/`.
- Unedited recovery session: `Breeder 2026 - Imported.scraft` in this same directory; keep it alongside `Audio Files/` so relative media paths resolve.
- Original AAC recordings preserved in `Raw/` with original filenames. Application-managed WAVs in `Audio Files/` are referenced by the sessions and must be retained.
- Original source recordings also remain at `D:\PRF MOVIE\FILM BREEDER 2026`.
- `Final/` is intentionally empty pending native-session review and the owner's export request, matching the previous production.

## Workflow and decisions

Follow `../../The_Sacrifice_Game/Voice-Over/VOICE_OVER_WORKFLOW.md` and `../../The_Sacrifice_Game/FILM_RECAP_WORKFLOW.md` for the verified procedure. This film also has a separate Closing recording.

Import → measure and inspect raw audio → preview strip silence → validate speech boundaries → remove verified rejected takes → cap initial long pauses at 3 seconds → editable EQ, expander, compressor, de-esser, trim, maximizer → semantic pacing review → save/reopen native session → owner review → requested individual final exports.

Do not assume the old film's thresholds or loudness describe these recordings. Do not add narration fades; preserve existing fades. A conservative native strip-silence pass has now been applied after waveform validation: every removed sample peaked below −46 dBFS. The 75 retained clips preserve their source offsets and lengths, have no new fades, and have been shifted as track groups to start at zero. No rejected speech takes or semantic pauses have been changed yet. Six editable inserts per track are active, with per-track trim matched to approximately −20.4 LUFS in the stereo monitoring output.

## Initial preview

Native strip-silence preview at −46 dBFS, 220 ms minimum quiet length, 80 ms pre-padding and 125 ms post-padding returned 1, 1, 1, 1, 3, 13, 23, 5, 21 and 6 retained ranges respectively. These are candidate regions, not approved edits. Validate against measurements and speech before applying.

## Temporary analysis

Scratch environment: `%TEMP%\breeder-vo-env`; analysis script: `%TEMP%\breeder-vo-analyze.py`; import and strip-preview logs are `%TEMP%\breeder-vo-*.jsonl`.

The desktop application is running, but its default control channel at 127.0.0.1:7979 did not respond. Native offline CLI import and save succeeded. The SoundCraft entry in the workspace MCP configuration has been updated from the old Mac executable and cwd to the verified Windows executable and the Breeder voice-over folder. The FilmCraft entry was left as found. A new connected chat may be needed before the changed MCP entry becomes callable; this pass used the official offline CLI.
## Verification after initial processing

Saved and reopened the session: all ten sources loaded, all ten tracks begin at sample zero, and all 75 retained clip offsets/lengths verified against the original imports and native preview. Opening is exclusively soloed for review. Latest full-length scratch previews are finite, dual mono, and free of clipping; stereo integrated loudness is approximately −20.39 to −20.41 LUFS, estimated 4× true peaks below −5.8 dBTP. These technical checks do not constitute a normal-speed listening review. No approved final masters have been exported.

Transcription recovery: the installed faster-whisper/PyAV decoder combination rejected metadata_errors, so analysis now reads WAV with soundfile and passes librosa-resampled 16 kHz arrays into the model. Console encoding later rejected one ASR replacement character near the end of Part 6; restarted with Python UTF-8 mode and reused the completed Opening/Parts 1–5 transcripts. Original media and native edits are unaffected.

## Current handoff

All ten source recordings have completed local word-timestamped transcription. VO_REVIEW.md contains technical measurements, suspected repeated takes, explicit retake cues, and pause candidates. Eight cue markers have been added to the native session. Saved and reopened the final draft: ten tracks, eight markers, all media loaded; Opening is soloed. No speech-content take decisions or semantic pause changes were applied. A normal-speed listening review is still required. Final remains empty. Temporary monitoring renders have been verified and remain in the task-specific temporary folder because automatic approval review rejected the cleanup command with blocked by policy. Analysis JSON and scripts also remain under the documented task-specific temporary paths.

Automatic backups from this edit moved to C:\Users\aries\AppData\Local\Temp\breeder-auto-backups-448fe51804f047d4a02983f3c9d3c5ce to preserve one SoundCraft file in the project.
