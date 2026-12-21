# Other Mommy 2026 — work log

## 2026-12-19 — Project directory organization

Project files are kept together in `Other_Mommy_2026/`, directly under the workspace root. Existing movie/subtitle and script files were preserved in place. No native FilmCraft project or VO session was present during this organization pass.

Standard working directories: `Movie/`, `Script/`, `Voice-Over/Raw/`, `Voice-Over/Final/`, `Images/`, and `Final/`. Empty unused technical folders were removed; create them when actually needed. No media edits or exports were performed.

Follow [global workflows](../workflow/README.md) and the user's latest project instructions.

## 2026-12-19 — SoundCraft technical first pass

Imported the owner's nine raw recordings (Opening, Parts 1–7, Closing) into `Voice-Over/Other Mommy 2026 - Voice-Over.scraft`, with one named mono track per take, all beginning at 0:00. Kept the native 44.1 kHz rate and original AAC files intact. Preserved an unprocessed recovery session beside it. Retained SoundCraft's referenced managed WAV files in `Voice-Over/Audio Files/`; no supported relink operation was exposed by the installed native CLI catalog.

Used only SoundCraft CLI for session editing and audio rendering. Added an editable conservative EQ/expander/compressor/de-esser/trim/maximizer chain. Matched isolated temporary renders to −20.50 LUFS (native measured range −20.504 to −20.495), with maximum true peak −5.838 dBTP. Reopened both sessions, verified all nine loaded sources, active insert settings, and unchanged clip data relative to raw import. Opening is exclusively soloed, cursor at zero, transport stopped.

This is a technical setup and processing pass, not an approved editorial/mastering handoff. Automatic strip-silence was previewed but not applied. Listening, retake/breath review, script-completeness checking and pacing decisions remain pending. No final audio master or video was exported. Desktop opening could not be verified because local SoundCraft control connections were denied by the environment; native session reopening and renders were verified headlessly.

Exact settings and per-track measurements are consolidated below. The source movie was reported missing locally; it was not required for this audio pass. Refreshed only this film's media inventory after the session/media additions.

SoundCraft automatic backup paths were relative to their containing folder. Preserved the latest native recovery (`Voice-Over backup 2.scraft`) beside the working session and verified all sources load there. Removed only the older auto-backup after proving it byte-identical to the retained raw-import session. No native session contents were rewritten manually.

## 2026-12-19 — Single SoundCraft session correction

Owner explicitly requested one session file only and SoundCraft CLI only for audio work. The sole working session is `Voice-Over/Other Mommy 2026 - Voice-Over.scraft`, containing Opening, Parts 1–7 and Closing on nine named tracks. Continue editing this file in place; do not create additional raw-import/processing session deliverables or separate edit-note documents for this film.

Reopened the main session using SoundCraft CLI and verified all nine loaded sources, all nine tracks and six active inserts per track. Compared both assistant-created older session copies against the current session: all clip data and linked sources match; the current session retains the processing. Removed those two copies under the owner's explicit one-file instruction. Kept the original AAC recordings and WAV media referenced by the sole session. Consolidated the separate edit notes into this existing work log, then removed that redundant notes file. No session audio, clip position, processing or source media was changed during consolidation. Earlier backup references above describe the prior state and are superseded by this correction.

## Editable processing

| Insert | Settings |
| --- | --- |
| EQ 7-Band | High-pass 70 Hz, 12 dB/oct; other EQ bands flat |
| Expander/Gate | Threshold −48 dB, ratio 1.5:1, maximum attenuation 8 dB, attack 1 ms, hold 100 ms, release 180 ms |
| Compressor | Threshold −23 dB, ratio 2.3:1, attack 9 ms, release 115 ms, knee 6 dB, makeup 0 dB |
| De-Esser | 6.2 kHz, threshold −27 dB, reduction limited to 2.5 dB |
| Trim | Individually matched from isolated native test renders; see table |
| Maximizer | Threshold 0 dB, ceiling −3 dB, release 80 ms |

These are conservative technical starting settings, pending listening review. The limiter precedes the mono track's center-pan attenuation; isolated stereo test renders measured −6.0 dBFS sample peaks.

## Technical verification

Native CLI test renders: 44.1 kHz, 32-bit float stereo WAV, normalization and dither off. These were temporary verification files, not approved masters. SoundCraft measured integrated loudness, sample peaks and true peaks. All nine isolated renders have true peaks below −5.8 dBTP and retain the complete original duration.

| Track | Duration | Trim gain (dB) | Integrated LUFS | True peak (dBTP) |
| --- | ---: | ---: | ---: | ---: |
| VO OPENING | 0:44.16 | 4.98 | -20.50 | -5.98 |
| VO PART 1 | 0:55.26 | 5.09 | -20.50 | -5.91 |
| VO PART 2 | 2:42.14 | 4.82 | -20.49 | -5.97 |
| VO PART 3 | 3:37.15 | 5.08 | -20.50 | -5.84 |
| VO PART 4 | 4:13.28 | 5.00 | -20.50 | -5.97 |
| VO PART 5 | 3:30.49 | 4.64 | -20.50 | -5.94 |
| VO PART 6 | 2:54.41 | 4.63 | -20.50 | -5.98 |
| VO PART 7 | 1:05.83 | 4.76 | -20.50 | -5.98 |
| VO CLOSING | 0:31.16 | 4.48 | -20.50 | -5.98 |

Reopened the saved native session and verified every active insert and parameter. Compared all clip dictionaries with the raw-import snapshot: source IDs, offsets, starts, lengths, clip gains and fades are identical. No missing audio sources were found. The unprocessed recovery session was verified before its removal under the explicit one-file instruction.


## 2026-12-19 — Editorial cleanup audit, awaiting analysis clarification

User authorized breath cleanup, confirmed bad-take removal and pause adjustment, following the workflow with SoundCraft CLI only. Reread the central rules, VO workflow, script and current log. Reopened the sole session with native full inspection; all nine source files are loaded and no manual clip changes were present.

Used native `edit.strip_silence_preview` read-only on all nine tracks at −46/−43/−40 dBFS, 1,000 ms minimum quiet duration and 80/125 ms padding to audit longer candidate pauses. At −40 dBFS the reported interior gaps range approximately 0.798–2.568 seconds. These are threshold candidates, not content-verified pauses or confirmed breaths. No silence stripping, take deletion or pause moves were applied.

The installed CLI (0.21.0) exposes `setup.transcription_settings`, but enabling Indonesian transcription in an unsaved headless invocation returns only the setting; track/session inspection exposes no transcript. No native CLI command for obtaining speech transcription was found. A short native-rendered monitoring sample was produced and removed; it did not provide usable listening evidence for editorial decisions, so no listening review is claimed. Asked whether local read-only transcription/waveform analysis from the workflow is permitted while retaining CLI-only editing/rendering. Dependent editorial work awaits the owner's response. Full inspection at the end matches the starting session exactly, and exactly one `.scraft` remains.


## 2026-12-19 — Librosa analysis authorized; dependency unavailable

Owner instructed using librosa for waveform analysis, while audio edits/renders remain native SoundCraft CLI operations in the sole existing session. Reopened and fully inspected that session. Generated isolated native 32-bit float previews for all nine tracks without saving session changes.

Librosa is not installed in the available Python environments, was not found in the local uv/package caches or the targeted installed-package search, and macOS indexed search returned no copy. Created the temporary analysis environment at `/tmp/prf_movie_audio_analysis` using local Python 3.13. Installation from PyPI failed because the execution environment could not resolve pypi.org; a second download route also failed. No dependency installation completed, so no librosa analysis or editorial cleanup is claimed.

Pending unblock command for the owner's terminal: `uv pip install --python /tmp/prf_movie_audio_analysis/bin/python librosa`. Once available, continue with read-only waveform analysis, native CLI edits and content verification before rejecting takes. All nine temporary preview WAVs were removed. Final full inspection exactly matches the starting session; one `.scraft` remains, all sources load, and existing processing is unchanged.

## 2026-12-19 — Librosa installed offline; editorial cleanup saved

Resolved the dependency blocker independently. A broader local search found librosa 0.11.0 and its dependencies in an existing package cache that the earlier search missed. Copied cached package contents and a compatible Python runtime into temporary storage, then installed offline into `/tmp/prf_movie_librosa`. Verified librosa loading and RMS computation. No browser, app UI, existing app installation or app settings were used or changed during this continuation. Existing package caches were read only. No audio was uploaded or sent externally.

All audio edits and test renders used SoundCraft CLI 0.21.0. Librosa, NumPy/SciPy and local CPU speech recognition were read-only analysis. The cached MLX backend could not initialize without a Metal device, so the transcript check used the already-cached multilingual Whisper tiny ONNX model on CPU. Transcription was approximate and contained name/token errors; it was used to locate likely retakes and checked again on short passages. No spoken words were rewritten to match recognition output or the script.

Saved the sole native session `Voice-Over/Other Mommy 2026 - Voice-Over.scraft`. Each track has its original playlist and an active cleaned playlist inside this same file, allowing recovery without duplicate session deliverables. Removed only the two auto-backups created by this operation after matching their hashes to the recorded previous states and verifying the current saved session, as required by the owner's explicit single-file instruction. Original AAC recordings and all nine referenced managed WAVs remain intact. Source checksums, source paths and the existing editable processing chain are unchanged.

### Retake and duplicate cleanup

Removed 11 source ranges covering abandoned/repeated recording attempts, attached recording directions, and one paragraph duplicated across Parts 2/3. Kept complete performances and protected adjacent words with approximately 120/125 ms margins, choosing low-amplitude sample boundaries. Source times below refer to the original recordings, before pause movements.

| Track | Rejected source range | Reason / retained performance |
| --- | --- | --- |
| VO PART 2 | 1:42.88–2:00.58 | Two abandoned kitchen-reveal starts; keeper at 120.696 |
| VO PART 2 | 2:15.34–2:42.14 | Duplicate police/return-home paragraph; complete revised take retained at Part 3 start |
| VO PART 3 | 0:46.14–0:57.46 | Abandoned bedtime sentence; complete keeper at 57.579 |
| VO PART 3 | 1:47.36–2:10.79 | Two abandoned Frank-introduction takes and recording directions; keeper at 130.912 |
| VO PART 3 | 2:49.32–3:01.34 | Abandoned party-silence take and recording directions; keeper at 181.458 |
| VO PART 4 | 1:15.84–1:21.66 | Repeated reaction; keep the clearer first Loh kok bisa take |
| VO PART 4 | 1:39.45–2:36.91 | Two earlier toilet-scene takes and recording directions; complete later take at 157.033 |
| VO PART 4 | 3:04.24–3:25.92 | Two abandoned meeting-Frank starts; complete keeper at 206.042 |
| VO PART 5 | 0:46.46–0:54.45 | Abandoned possession-request sentence; complete keeper at 54.571 |
| VO PART 5 | 1:42.21–2:10.35 | Two earlier Ruth-arrival takes; complete keeper at 130.468 |
| VO PART 6 | 1:58.24–2:03.44 | Abandoned Mendengar pengakuan si ibu start; complete keeper at 123.559 |

### Breath, room-tone and pacing cleanup

Used librosa at the native 44.1 kHz rate, 20 ms RMS frames and approximately 5 ms hops; compared fixed-reference −46/−42/−38 dBFS boundaries. Cleared low-level room tone in Slip mode only after retaining 125 ms after / 80 ms before neighboring speech and excluding loud transients. Removed leading recording delay and moved each cleaned track as a group to 0:00.

Attenuated seven isolated low-level non-periodic breath/noise regions by 6 dB using editable clip gain. These were selected from between-phrase regions using RMS, spectral flatness, periodicity and speech-edge protection. Preserved neighboring consonants and retained uncertain breaths/ad-libs. No new fades, time stretch, pitch shift or speech-speed changes were applied.

Made 37 initial long-gap adjustments and 28 subsequent waveform-guided refinements to pauses fragmented by retained low-level sounds. These counts describe editing passes and are not 65 distinct pauses. Targets generally retained 0.85–1.20 seconds for sentence/scene/reveal transitions, with a wider 1.40-second dialogue cue in Part 1. Where retained sounds prevented the preferred target, shortened only available empty gaps; no word, breath or clip was sped up or truncated to force the target. The final −38 dBFS low-RMS audit found no interior pause longer than 3 seconds; the largest measured interval was about 2.41 seconds. Source offsets, clip lengths and unrelated gap lengths were preserved when moving following clips.

Uncertain asides and short reactions were retained, including the Part 2 ending aside, the later Part 4 aside, the comic reaction in Part 6 and its cliffhanger cue. The supplied script differs from portions of the actual recordings; cleanup follows the recorded performance rather than silently changing its wording to the script.

### Saved-session verification

Reopened the final session headlessly and verified all nine sources loaded, active cleaned playlists, original playlists, clip geometry, breath gains, unchanged insert parameters and the original raw playlist contents. Re-rendered every track with SoundCraft CLI after reopening: all nine renders are sample-for-sample identical to the checked staged renders. Librosa/NumPy waveform comparisons checked 88 retained speech windows against the original processed recordings, with correlation above 0.99998 at the expected sample positions. All renders contain zero full-scale samples. Native true-peak measurements remain below −5.83 dBTP, and integrated loudness remains close to −20.5 LUFS without changing the approved track processing.

This was waveform/transcript review and sampled spectrogram inspection, not a full normal-speed listening review. No final masters or video were exported. Only temporary native test renders were produced, and those WAVs were removed after validation. Opening is exclusively soloed, playback is stopped, and the cursor is at 0:00.

| Track | Original duration | Cleaned duration | Integrated LUFS | Native true peak (dBTP) |
| --- | ---: | ---: | ---: | ---: |
| VO OPENING | 0:44.16 | 0:39.60 | -20.50 | -5.98 |
| VO PART 1 | 0:55.26 | 0:50.86 | -20.50 | -5.91 |
| VO PART 2 | 2:42.14 | 1:52.33 | -20.47 | -5.97 |
| VO PART 3 | 3:37.15 | 2:45.40 | -20.42 | -5.84 |
| VO PART 4 | 4:13.28 | 2:38.16 | -20.39 | -5.97 |
| VO PART 5 | 3:30.49 | 2:48.06 | -20.42 | -5.94 |
| VO PART 6 | 2:54.41 | 2:39.56 | -20.45 | -5.98 |
| VO PART 7 | 1:05.83 | 0:58.51 | -20.49 | -5.98 |
| VO CLOSING | 0:31.16 | 0:29.94 | -20.47 | -5.98 |

Total narration across all parts: **20:13.89 → 15:42.43**. Updated only this film's media inventory; the previously missing movie remains the sole known media-availability issue.

## 2026-12-19 — Timing adjusted from the owner's latest manual cuts

The owner supplied new cuts on all nine active tracks and requested timing adjustment. Reopened the current native session with SoundCraft CLI and verified the new clip IDs/counts against the prior agent version before editing. This owner's saved state, rather than the earlier cleanup snapshots, was the authoritative input.

Changed only timeline positions with native `edit.move_clips` in Slip mode. Preserved all 332 owner-selected clips exactly: IDs, source references, source offsets, lengths, gains, fades, mute/lock flags, names and order are unchanged. No clips were added, removed, split or trimmed. Existing inserts, mixer levels, routing, active/inactive playlists, track metadata and the owner's mute/solo settings are unchanged. In particular Part 1 was already muted and Closing soloed; monitoring renders temporarily isolated/unmuted each part, then the owner's stored state was restored. Each track now begins at 0:00, and playback/cursor were reset to zero.

Adjusted 56 pauses individually using the narration context and the latest native clip edges, with librosa/NumPy read-only waveform checks. Retained wider scene/reveal beats and the Part 1 original-film dialogue cue; already short pauses were preserved. No stretching, pitch change or processing adjustment was applied. Total narration across the parts changed from 15:36.603 to 14:48.678.

Saved in the same working `.scraft` file; no additional working session or notes deliverable was created. Preserved the owner's existing recovery files, including restoring any file the native rolling-backup policy pruned from an exact temporary byte copy. Native automatic recovery files remain in the existing technical Backups directory. No app UI was opened or controlled.

Reopened the saved session and verified the exact expected positions, all nine loaded sources, every preserved clip field and all inactive playlists. All nine native re-renders are sample-for-sample identical to the validated staged renders. Waveform comparisons checked 327 retained speech windows at their new expected positions, with correlation above 0.99997; no full-scale samples were found. Native loudness remains approximately −20.5 to −20.4 LUFS and true peaks below −5.83 dBTP. Verification was waveform/context review, not a full normal-speed listening review. No final audio masters or video were exported. Temporary monitoring WAVs were removed after verification.

Source-media requirements and links did not change. Updated only the existing main project's recorded file size in this film's manifest; did not add generated recovery files to the shared media inventory.

| Track | Owner's clips retained | Pauses adjusted | Before | After | LUFS | True peak dBTP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| VO OPENING | 12 | 4 | 0:39.276 | 0:36.600 | -20.49 | -5.98 |
| VO PART 1 | 19 | 2 | 0:50.653 | 0:47.624 | -20.46 | -5.91 |
| VO PART 2 | 45 | 6 | 1:52.035 | 1:46.492 | -20.44 | -5.97 |
| VO PART 3 | 56 | 9 | 2:45.157 | 2:36.146 | -20.44 | -5.84 |
| VO PART 4 | 53 | 11 | 2:37.994 | 2:31.503 | -20.40 | -5.97 |
| VO PART 5 | 57 | 9 | 2:47.803 | 2:38.648 | -20.42 | -5.94 |
| VO PART 6 | 62 | 11 | 2:38.113 | 2:29.035 | -20.44 | -5.98 |
| VO PART 7 | 19 | 3 | 0:56.981 | 0:54.540 | -20.48 | -5.98 |
| VO CLOSING | 9 | 1 | 0:28.590 | 0:28.090 | -20.46 | -5.98 |

### Timing change record

Times refer to the owner's pre-adjustment timeline. The listed target is the exact resulting gap between the two retained clip edges; every following clip on that track moved by the same difference.

| Track | Original pause start | Old gap seconds | New gap seconds | Reason |
| --- | ---: | ---: | ---: | --- |
| VO OPENING | 0:03.975 | 0.963 | 0.600 | greeting continuation |
| VO OPENING | 0:08.293 | 1.858 | 0.700 | opening introduction |
| VO OPENING | 0:21.008 | 1.457 | 0.800 | film premise transition |
| VO OPENING | 0:31.208 | 1.264 | 0.850 | opening call into story |
| VO PART 1 | 0:12.895 | 2.883 | 0.800 | parents leave / next beat |
| VO PART 1 | 0:28.566 | 1.931 | 1.100 | original-film dialogue cue after mengucapkan |
| VO PART 2 | 0:19.318 | 2.504 | 0.750 | change of focus to Ursula |
| VO PART 2 | 0:40.371 | 1.331 | 0.750 | Bela playing / next scene |
| VO PART 2 | 1:00.293 | 1.073 | 0.750 | lunch scene |
| VO PART 2 | 1:18.948 | 2.849 | 0.950 | Other Mommy reveal |
| VO PART 2 | 1:37.246 | 1.054 | 0.650 | clean transition into retained kitchen take |
| VO PART 2 | 1:48.893 | 1.154 | 0.650 | narrator reaction |
| VO PART 3 | 0:27.842 | 2.423 | 0.800 | bedtime scene |
| VO PART 3 | 0:40.926 | 1.179 | 0.800 | Other Mommy at night |
| VO PART 3 | 0:59.168 | 1.328 | 0.850 | anniversary-party transition |
| VO PART 3 | 1:17.041 | 1.888 | 0.650 | Kelvin in the bedroom |
| VO PART 3 | 1:30.196 | 1.124 | 0.650 | retained Frank introduction |
| VO PART 3 | 1:42.140 | 1.772 | 0.700 | party action continues |
| VO PART 3 | 1:54.948 | 2.083 | 0.700 | Kelvin offers his trick |
| VO PART 3 | 2:08.995 | 1.145 | 1.000 | party vanishes / reveal |
| VO PART 3 | 2:24.254 | 3.046 | 0.900 | Bela recognizes the imitation |
| VO PART 4 | 0:13.709 | 1.361 | 0.650 | Bela flees to her room |
| VO PART 4 | 0:35.499 | 1.377 | 0.800 | Frank offers refuge |
| VO PART 4 | 0:48.030 | 1.379 | 0.750 | arrival at Frank house |
| VO PART 4 | 1:06.926 | 1.372 | 0.750 | contact-lens reaction |
| VO PART 4 | 1:27.636 | 1.209 | 0.850 | night / toilet scene |
| VO PART 4 | 1:41.834 | 1.411 | 0.550 | same conversation continues |
| VO PART 4 | 1:55.107 | 1.131 | 0.650 | meeting Frank |
| VO PART 4 | 2:06.004 | 1.073 | 0.950 | real Frank / monster reveal |
| VO PART 4 | 2:18.032 | 1.876 | 0.850 | escape after Frank death |
| VO PART 4 | 2:35.162 | 0.924 | 0.450 | same narrator aside |
| VO PART 4 | 2:36.513 | 1.005 | 0.450 | same narrator aside |
| VO PART 5 | 0:22.010 | 1.633 | 0.750 | play area transition |
| VO PART 5 | 0:43.049 | 1.754 | 0.650 | retained possession-request take |
| VO PART 5 | 0:55.969 | 1.831 | 0.750 | room and time shift |
| VO PART 5 | 1:03.482 | 1.116 | 0.850 | ocean transition |
| VO PART 5 | 1:14.167 | 2.380 | 0.850 | back to the car |
| VO PART 5 | 1:42.058 | 1.078 | 0.850 | conversation beside the cliff |
| VO PART 5 | 1:56.691 | 2.360 | 0.750 | Ruth replies |
| VO PART 5 | 2:10.831 | 2.307 | 0.850 | bringing in the ghost hunters |
| VO PART 5 | 2:31.315 | 1.825 | 0.900 | ritual begins |
| VO PART 6 | 0:13.739 | 2.007 | 0.850 | ritual turns into attack |
| VO PART 6 | 0:25.300 | 1.895 | 0.850 | next morning |
| VO PART 6 | 0:39.196 | 1.087 | 0.800 | back at home |
| VO PART 6 | 0:46.486 | 2.353 | 0.950 | monster appears |
| VO PART 6 | 0:58.549 | 1.488 | 0.650 | basement / confession begins |
| VO PART 6 | 1:16.745 | 1.207 | 0.750 | comic reaction |
| VO PART 6 | 1:18.463 | 1.132 | 0.850 | after the comic reaction |
| VO PART 6 | 1:31.235 | 2.646 | 0.850 | Ursula confession continues |
| VO PART 6 | 1:51.840 | 1.131 | 0.750 | Bela reacts to confession |
| VO PART 6 | 2:05.814 | 1.088 | 0.950 | the imitation appears |
| VO PART 6 | 2:20.514 | 1.100 | 0.850 | Bela changes her response |
| VO PART 7 | 0:15.310 | 2.136 | 0.850 | family reunited |
| VO PART 7 | 0:30.529 | 1.088 | 0.900 | Christmas epilogue |
| VO PART 7 | 0:40.389 | 1.752 | 0.850 | question about the scar |
| VO CLOSING | 0:17.965 | 1.195 | 0.800 | closing sign-off |

## 2026-12-19 — All nine final voiceover WAVs exported

Owner explicitly requested all Other Mommy voiceover tracks exported to `Voice-Over/Final` using SoundCraft CLI. Reopened and verified the latest saved working session before rendering; all nine linked sources loaded and the current manual cuts, timing and editable processing were retained.

Exported Opening, Parts 1–7 and Closing from sample zero to each track's last clip end. Temporarily isolated and unmuted each intended track (including the normally muted Part 1) in unsaved headless CLI invocations. Native `file.bounce_mix` rendered WAV at the native **44,100 Hz, 32-bit float**, normalization and dither disabled. Each stereo staging render contained two bit-identical channels.

Created final **mono 32-bit float WAVEX** files entirely through native SoundCraft operations: imported each processed staging render into a temporary headless session, used `track.split_into_mono`, and used the native session writer to materialize the left-channel floating-point WAV. Copied that verified native file to its requested final filename. No external audio encoder or Python audio writer was used. Temporary native sessions stayed outside the film project and were removed after verification. Native WAVEX headers replace the staging file's empty BWF origin/date/description fields; its time reference was zero.

All final mono samples match the processed staging channel sample-for-sample. Verified one channel, Float32 format, native rate, exact frame count/duration, non-silent audio, no clipping and byte-exact publication copies using SoundCraft CLI info and independent read-only audio inspection. Native staged true peaks below −5.83 dBTP apply to the identical retained mono channel. The table reports staged stereo LUFS; no normalization or gain compensation was applied during channel de-duplication.

Reopened the source session after exporting: full inspection and file checksum match the pre-export state, including all 332 cuts, active playlists, effects, saved mute/solo settings and cursor. The main session was never saved or modified during export. No apps were opened or controlled and no video was exported. This was technical export verification, not a new full listening review.

The existing directory was spelled `FInal` on disk; normalized its case to the requested `Final` and updated the new export inventory paths. No previously delivered files were replaced.

| Final file | Frames | Duration | Channels | Format | Native staged stereo LUFS | Retained-channel true peak dBTP |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| VO OPENING.wav | 1614080 | 0:36.600 | 1 | 44.1 kHz / 32-bit float | -20.49 | -5.98 |
| VO PART 1.wav | 2100212 | 0:47.624 | 1 | 44.1 kHz / 32-bit float | -20.46 | -5.91 |
| VO PART 2.wav | 4696294 | 1:46.492 | 1 | 44.1 kHz / 32-bit float | -20.44 | -5.97 |
| VO PART 3.wav | 6886051 | 2:36.146 | 1 | 44.1 kHz / 32-bit float | -20.44 | -5.84 |
| VO PART 4.wav | 6681289 | 2:31.503 | 1 | 44.1 kHz / 32-bit float | -20.40 | -5.97 |
| VO PART 5.wav | 6996380 | 2:38.648 | 1 | 44.1 kHz / 32-bit float | -20.42 | -5.94 |
| VO PART 6.wav | 6572458 | 2:29.035 | 1 | 44.1 kHz / 32-bit float | -20.44 | -5.98 |
| VO PART 7.wav | 2405198 | 0:54.540 | 1 | 44.1 kHz / 32-bit float | -20.48 | -5.98 |
| VO CLOSING.wav | 1238749 | 0:28.090 | 1 | 44.1 kHz / 32-bit float | -20.46 | -5.98 |

Refreshed this film's media inventory with all nine final WAVs and the newly present 4K source movie, without changing the movie. Retained the existing missing 1080p requirement. Generated rolling recovery sessions were excluded from the shared inventory; no recovery files were removed or edited.


## 2026-12-19 — Opening and Closing background music

The official LoopCraft CLI saved two editable music beds in `Music/` under the standard Opening BGM and Closing BGM project names. The 36.600-second Opening uses one complete solo piano performance in both Pattern and Song mode. The cue uses the recorded Kawai upright from [FreePats](https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html#UprightKW), released under CC0. The SoundFont is in `Music/` beside the project. The 28.090-second Closing uses a sparse felt-piano progression and muted strings. Both cues keep their narration timing, section markers and end fades.

Reopened both canonical projects in the CLI. This is a project-only revision.

The preceding opening loaded the right-hand pattern for 12.203 seconds on a fresh session, without the playlist volume automation. It measured 8.97 dB louder over the first 12 seconds than the song. The new opening places both hands in one 12-bar pattern and uses a fixed mixer level. The two modes produced identical samples in a headless in-memory check. The cue now has 69 notes with space between phrases. Its music-only sample peak was −21.97 dBFS. Over active narration windows the stereo piano bed was 19.31 dB below centered VO at the median and 9.40 dB below at its closest. The revision was saved to the native LoopCraft project.


## 2026-12-19 — Opening piano phrasing

Rewrote the opening as three connected four-bar phrases in D minor for the recorded Kawai upright. The descending melody returns over different bass notes, with a brighter middle phrase and a suspended dominant leading to a quiet final cadence. The piano score remains one complete pattern, with the existing narration markers and 36.600-second duration.

Reopened the project with LoopCraft CLI and checked both playback modes in memory. They delivered identical samples. The piano peaks at −22.95 dBFS and sits a median 17.00 dB below the centered VO in active narration windows.

## 2026-12-19 — Opening two-hand piano performance

Rewrote the opening as a playable two-hand piano performance. The A–G–F melody returns over a different bass in the last phrase. Sustained shells carry the harmony and give the melody room. The middle phrase rises once to a B-flat before the return and a quiet D-minor cadence.

Checked the score for hand crossing, repeated pitches, spans and simultaneous notes. There are 79 notes, with at most two keys held per hand and four in total. The duration is 36.600 seconds. Pattern and Song playback matched sample for sample in memory, and the piano stayed 18.03 dB below centered narration at the median active window.

## 2026-12-19 — Opening close-position piano rework

Revoiced the opening in two fixed hand positions. The left stays within D3–A3 and plays at most two notes at a time. The right stays within B-flat3–F4 and carries a single melody. The parts were checked for reach between attacks, hand crossing and held-note overlaps, with at most three notes held at once. The melody returns over different inversions and settles into a quiet D-minor resolution. The single full-length pattern is named Close-position piano.

Applied the edit to the saved project on disk and retained its mixer setting. The 36.600-second project reopened in LoopCraft CLI with the upright piano loaded. Pattern and Song playback matched in the in-memory check. The music-only peak was −22.74 dBFS, with a median 17.73 dB separation from centered narration in active windows.

## 2026-12-19 — Pixabay piano sting under Opening VO

Downloaded the original 38.568-second stereo MP3 from Pixabay and retained it in `Music/`. It is Tomas Herudek’s Horror Music Sting – Scary Piano Melody, asset 545297, under the Pixabay Content License. [Source listing](https://pixabay.com/sound-effects/musical-horror-music-sting-scary-piano-melody-545297/) · [License](https://pixabay.com/service/license-summary/).

In the live SoundCraft voice-over session, placed the sting on `OPENING BGM` directly below `VO OPENING`. It starts at zero and ends at exactly 36.600 seconds (1,614,060 samples). Applied a two-second linear clip fade from 34.600 to 36.600 seconds and set the music fader to −26.0 dB. A read-only comparison with the finished opening VO measured typical separation of about 18 dB in active speech windows. The original MP3 and the session’s managed stereo source are both inventoried.

Saved the native project and reopened it headlessly to confirm the clip, fade, source link and mixer settings. Both opening tracks are soloed for review at 0:00. All existing VO clips, insert settings and mutes matched the live session from before the edit. This was an editable session pass only.

## 2026-12-19 — Opening narration and piano stereo mix

Exported `Voice-Over/Final/Other Mommy 2026 - Opening Mix.wav` with SoundCraft CLI from 0:00 through the final opening narration sample. The export contains only `VO OPENING` and `OPENING BGM`. The original scary piano sting remains at −26 dB with its two-second fade. The file is stereo 32-bit float WAV at 44.1 kHz, with 1,614,080 frames (36.600454 seconds), −20.40 LUFS integrated and −5.84 dBTP. Normalization and dither were disabled.

Compared the decoded output with the existing opening narration plus the stereo sting at the saved gain and fade. The maximum sample difference was below 0.00000003, both channels contained distinct piano signal, and there were zero clipped samples. The mix was copied byte-for-byte to Final. The existing narration master and saved session were preserved.


## 2026-12-19 — Closing piano under narration

Downloaded Universfield’s 30-second Dark Crime Piano cue, Pixabay asset 363000, to `Music/`. The [source listing](https://pixabay.com/music/crime-scene-dark-crime-piano-30s-363000/) and [Pixabay Content License](https://pixabay.com/service/license-summary/) document the source and usage terms.

Added the piano to the existing SoundCraft session on `CLOSING BGM`, directly below `VO CLOSING`, with the fader at −14 dB. Used the end of the closing narration at sample 1,238,749 (0:28.090) as the reveal timing. The clip cuts to silence there, with a 5 ms de-click.

Verified the saved project loads all eleven sources and opens with the closing pair soloed at 0:00. The original MP3 and the managed stereo source are in the media inventory. No mix was exported.

## 2026-12-19 — Closing piano entrance and level

The source’s first clear piano note is about four seconds in. Moved that onset to 0:00 and repeated one four-second phrase on the same beat to cover the closing. Added an early level boost and a gentler level ride as the piano gets stronger. The cue still cuts to silence at 0:28.090. Saved the native SoundCraft session with the closing pair soloed. No mix export.

Raised both closing piano clips by 2 dB at the owner’s request. The existing level automation and 0:28.090 cutoff were preserved. Saved the SoundCraft session without a mix export.

## 2026-12-19 — Closing narration and piano stereo mix

Exported `Voice-Over/Final/Other Mommy 2026 - Closing Mix.wav` with SoundCraft CLI using the latest saved level and automation. The bounce contains only `VO CLOSING` and `CLOSING BGM`. It is a 44.1 kHz stereo 32-bit float WAV with 1,238,749 frames (28.090 seconds), -20.00 LUFS integrated and -5.62 dBTP. Normalization and dither were disabled.

Verified the format, the distinct stereo piano, the piano entrance, and the sum of the narration and cue. The file was copied byte-for-byte to `Final/`.

## 2026-12-19 — FilmCraft project setup

Created `Other Mommy 2026.fcproj` with FilmCraft CLI 0.21.0. The source is `Other.Mommy.2026.2160p.4K.WEB.x265.10bit.AAC5.1-[YTS.GG - YTS.BZ].mkv`, 3832 × 1736 at 24000/1001 fps, Rec. 709, with 48 kHz 5.1 audio. FilmCraft source fingerprint `92bc34ca6dc8d7a4`. The Indonesian SRT is available as a reference for the dialogue pass.

Set up Opening, Parts 1–7, and Closing at 1920 × 870, 24000/1001 fps, and 48 kHz stereo. Each section starts with its finished audio at zero. Opening and Closing use their stereo piano mixes. Parts 1–7 use the final narration WAVs. Created Main Edit for assembly after the section cuts.

Reopened the saved project with Opening active and verified all ten media links and each section’s audio assignment. Decoded a source frame with FilmCraft. Picture cutting begins with Opening.

## 2026-12-19 — Opening first picture cut

Cut the 878-frame Opening sequence in FilmCraft CLI. The eleven excerpts progress from Bela playing with her father to her approach to the closet. Placed the editable film title over the spoken title and faded the last eight picture frames to black. The finished stereo narration and piano mix runs from frame zero through the close.

Verified shot durations of 2.002 to 3.962 seconds and source gaps of 8.008 to 9.885 seconds within the Opening. The third shot runs at 78.43% to hold Russ’s reaction without catching the neighboring angle. See [the Opening cue sheet](Script/OPENING_EDIT_PLAN.md) for exact source and timeline ranges and the pending Part 1 join.

Rendered a temporary FilmCraft preview with all 878 frames and zero offline items. Reviewed frames on both sides of each cut and checked title, fade, and the opening mix. The preview audio matches the timing of the approved WAV with zero sample offset and a sample peak of -5.88 dBFS. Reopened the native project with the Opening active at frame zero. The cut is ready for normal-speed editorial review.

## 2026-12-19 — Opening title moved to the end

Moved the existing title from the middle of Opening to a 79-frame black end card after the final picture fade. The card begins at 36.620 seconds and uses centered white Avenir Next Heavy for OTHER MOMMY, with 2026 below it. The sequence now runs 957 frames (39.915 seconds). Checked native renders at the old title position and on the new card, then reopened Opening and verified the saved picture and audio tracks.

## 2026-12-19 — Opening title impact

Added Braam by unfa on the third audio track at frame 878, the first frame of the title card, at 36.620 seconds. The sound uses the first 79 source frames, with a fade over the final 18 frames. The native audio check measured a peak of -8.0 dBFS and a transient within the first title frame. Reopened the FilmCraft project and verified the 957-frame sequence and all media links. [Original sound and CC0 license](https://freesound.org/people/unfa/sounds/647712/)

## 2026-12-19 — Pause before the opening title

Added 16 frames of black and silence after the narration mix. The title and brass impact now start together at frame 894 (37.287 seconds), and Opening ends at frame 973 (40.582 seconds). Verified the pause in a native frame render and a temporary audio check, then reopened the saved FilmCraft project.

## 2026-12-19 — Opening cold open

Added a 3.003-second teaser on the first frame. The onscreen text reads “BELA PUNYA DUA MAMAH. SATUNYA TINGGAL DI LEMARI.” over a single shot of Bela and Russ. The shot runs at 62.5% speed and ends 9.009 source seconds before the next picture begins. Used a short passage of the existing licensed scary piano sting.

A six-frame black beat leads into the original opening narration at 3.253 seconds. The title and bam now land at 40.541 seconds. Verified the first view, teaser fade, black beat and narration entrance in a temporary FilmCraft preview. Reopened the saved timeline and verified all twelve media links.

## 2026-12-19 — Full-film hook selection

Scouted the full source using its 1,664 timed caption cues, images sampled across the 93-minute runtime, and denser reviews of promising moments. Replaced the early bedroom teaser with a 72-frame red playground tunnel scare, source 49:44.064–49:47.067. It uses the original synchronized film audio and the Indonesian caption “Kena kamu.” The flash-forward returns to the earlier bedroom scene after six black frames. This is the source-time reset at the teaser-to-Opening join. The narrated picture retains its 8–10-second source gaps.

Verified the red tunnel image, subtitle and black beat in a temporary FilmCraft preview. The scare peaked at -5.50 dBFS, and the existing narration still starts at frame 78 (3.253 seconds). Reopened the saved 1,051-frame sequence at frame zero.

## 2026-12-19 — Four-second opening hook

Extended the red tunnel teaser at its source IN by 23 frames. It now runs 95 frames (3.962 seconds) at 24000/1001 fps, the longest whole-frame duration within four seconds. The Indonesian subtitle follows the extended lead-in. The six-frame black beat leads to narration at 4.213 seconds. Verified the subtitle, black beat and narration timing in a temporary native preview. The hook peaked at -5.65 dBFS.

## 2026-12-19 — Red tunnel buildup

Added Bela calling “Daddo?” before the red tunnel scare. The hook now plays in two 3.962-second excerpts from the same tunnel scene, with 9.426 seconds between their source ranges. In the FilmCraft preview the setup peaks at -11.62 dBFS and the scare at -5.80 dBFS. The six-frame black beat leads to the narrated opening at 8.175 seconds. Verified both captions, the preview timing, and the media links after reopening the saved project.

## 2026-12-19 — Hook-to-opening impact

Placed the first six frames of the existing CC0 brass hit on A3 at 7.925 seconds, when the red tunnel scare cuts to black. Set clip gain to −9 dB and faded the last three frames before the opening narration enters at 8.175 seconds. The boundary audio preview measured a −10.00 dBFS peak for the hit and confirmed that the audio on either side matches the previous cut. Reopened the saved Opening sequence and verified all 12 media links.

## 2026-12-19 — Longer hook-to-opening pause

Extended the cut to black at 7.925 seconds to 30 frames. The brass hit rings for 26 frames with a 10-frame fade, followed by four silent frames before the narration and picture return at 9.176 seconds. Moved the narrated section and title card together by 24 frames to preserve their sync. Verified black at both edges and at the midpoint. The boundary audio matched the previous cut before the hit and after the narration returned, with a −10.00 dBFS peak on the hit. Reopened the 1,193-frame Opening and verified all 12 media links.

## 2026-12-19 — Hook zoom and two-second impact

Keyframed the first tunnel shot from its original framing to 114% of that scale. The second push-in accelerates as the hands enter, then settles at 120% before the cut to black. Extended the hook impact on A3 to 48 frames (2.002 seconds) with a 16-frame fade. Four silent black frames follow before the narrator and picture return at 10.093 seconds. Verified the zoom and black hold with native frame samples and measured a −10.00 dBFS impact peak in the boundary audio preview. Reopened the 1,215-frame Opening with all 12 media links online.

## 2026-12-19 — Stronger hook zoom

Increased the first tunnel push-in to 130% of the original framing. The second shot punches from 118% to 143% in half a second as the hands appear. Added position keyframes to keep the first reaching hand and Bela’s reaction readable. Compared FilmCraft frame samples before and after the edit, then reopened the saved Opening and verified the cut points, audio, captions, and all 12 media links.

## 2026-12-19 — Part 1 first picture cut

Cut the 1,207-frame standalone Part 1 sequence from the approved `VO PART 1.wav` recording. The recorded wording differs from the written draft. The picture starts with Bela and Russell dancing, introduces Ursula, and follows the bedtime scene to Bela at the closet. Added three character labels and a light exposure lift on the dark bedroom footage. The 14 excerpts run from 3.170 to 3.962 seconds, with 8.008 to 9.551 seconds of source time between adjacent excerpts. [Part 1 cue sheet](Script/PART_1_EDIT_PLAN.md)

Let Bela’s synchronized film whisper play at 26.401–29.947 seconds, with an Indonesian subtitle. Added 65 frames of room in the existing narration pause. Compared both narration passages sample-for-sample against the original playback and verified silence from the narrator throughout the film cue. The temporary native preview peaked at −6.00 dBFS. Reviewed the cut boundaries and sampled the labels, subtitle, and fade. Reopened at Part 1 frame zero with all 12 sources online.

The Opening’s final excerpt ends at source 210.585 seconds. Part 1 starts at source 76.451 seconds. Resolve the source-time reset before approving a direct join in Main Edit.

## 2026-12-19 — Part 1 dynamic zooms

Added editable Motion keyframes for scale and position across all 14 Part 1 shots. Used pullbacks for wider physical action and push-ins for character moments, with the strongest moves during the approach to the closet. Reviewed the framing at both ends of every shot and checked the character labels, subtitle, and fade in a native preview. Reopened Part 1 at frame zero with all 12 media links online and verified the original cut points, shot speeds, and audio timing.

## 2026-12-19 — Part 1 low-light grade

Lifted exposure and shadows on nine bedroom and closet shots from 18.977 seconds to the end of Part 1. Used smaller lifts around the lit doorway and windows, with highlight reduction to keep detail in the curtains. The grade tapers during the final eight-frame fade. Compared native before-and-after frames for each adjusted shot and checked the fade and 1,207-frame sequence in scratch previews. Reopened the saved Part 1 with all 12 media links online.

## 2026-12-19 — Part 2 first picture cut

Cut the standalone 2,636-frame Part 2 from `VO PART 2.wav`, from the morning speech rehearsal through the kitchen reveal. Added a next-morning card over the source flare, reframed three repeated angles, and lifted the darkest kitchen and hallway shots. The 41 excerpts run from 2.044 to 3.962 seconds with 8.008–9.968 seconds between source ranges. Part 2 enters the source 9.968 seconds after Part 1’s last excerpt. [Part 2 cue sheet](Script/PART_2_EDIT_PLAN.md)

Kept the source sound for the compass-to-shoes reveal at 76.326–80.289 seconds. Moved the second narration segment by 82 frames after splitting in silence, then compared the original narration samples on both sides of the cue. The native mix peaks at −6.00 dBFS. Reviewed the complete scratch preview’s shot boundaries, investigated three internal picture changes, and checked the final reframing and fade in native frame renders. Reopened the saved Part 2 at frame zero with all 12 sources online.

## 2026-12-19 — Part 2 morning recut and scar cue

Removed the “Keesokan paginya” card and shortened the source flare into daylight. Recut the morning in source order after the owner confirmed the 8–10-second gap rule. Two brief subtitled pieces of the original rehearsal let the scar close-up land on “luka di punggungnya.” The shot starts at 16.433 seconds, and native preview frames confirmed that the scar is visible during the line.

Added 199 frames (8.300 seconds) after the first narration sentence. The later picture and audio move together by that amount. Compared the approved narration and the original kitchen cue sample-for-sample at their revised positions. Verified all 41 finished shot durations and source gaps, including the join from Part 1, and reopened the 2,835-frame Part 2 with 12 sources online.

## 2026-12-19 — Part 2 opening without the flare

Removed the yellow flare footage and the fade into it. Part 2 starts on Bela rehearsing at source 248.832 seconds. Recut the next shot to maintain the 8–10-second gaps within Part 2 and preserve the existing narration and scar cue timing. Reviewed all 138 frames of the revised beginning in a native preview and reopened the saved project. The direct join from Part 1 is now 16.099 seconds in source time and needs review before Main assembly.

## 2026-12-19 — Part 2 rehearsal and kitchen cue corrections

Kept the early rehearsal on Bela and Russell and moved Ursula’s handbag search to the line about her missing contact-lens case. Retained the scar cue. Recut the kitchen for Bela’s reach, the original compass rattle and the cut to the compass on the floor. Reused the hovering shoes on the narration about her feet, followed by the face distortion on its own cue. The two cuts adjoining the footwear insert are the only source-gap exceptions inside Part 2.

Moved one passage of the approved narration 75 frames into an existing pause and kept the later VO in place. The 43-shot sequence still runs 2,835 frames, or 118.243 seconds. Checked the revised cue images and native stereo preview, which peaked at −5.77 dBFS. Reopened the saved Part 2 and verified all 12 media links. [Part 2 cue sheet](Script/PART_2_EDIT_PLAN.md)

## 2026-12-19 — Part 2 rehearsal pacing and Ursula’s departure

Removed the silent rehearsal footage and trimmed the source line before the next film line begins. The narrator resumes at 8.425 seconds with an 83 ms handoff after Bela’s line. The total cut is 136 frames. Compared native audio samples after the handoff and verified that the remaining mix matches the previous version sample for sample.

Kept Ursula and Russell’s conversation and her departure on screen through the complete line about coming home late. The cut to Russell asleep now sits between the two spoken sentences at 41.458 seconds. Recut Bela’s play, the compass discovery, and the lead-in to the refrigerator against their narration. Marked the source-gap exceptions needed for the morning continuity and documented the remaining cut points.

Checked both revised passages in native picture previews and the full native audio mix at −5.77 dBFS. Reopened the 2,699-frame sequence with all 12 media links online. [Part 2 cue sheet](Script/PART_2_EDIT_PLAN.md)

## 2026-12-19 — Part 2 picture and sound revision

Shortened the kitchen pause, brought up Bela’s original line, and recut the glasses, refrigerator, arrival, compass retrieval and ending. Russell sees the figure under the table before the final doorway shot. Verified all narration passages against the previous mix, the two linked source cues, the saved sequence and all twelve links. The 43 excerpts run 2,628 frames. The cue sheet flags three unresolved source gaps and the two cuts for the requested shoe insert.

## 2026-12-19 — Part 2 original dialogue and doorway reveal

After “tiba-tiba,” Bela’s reply plays in sync with the film at normal speed for 58 frames. C1 reads “Aku tahu ini kamu.” Added 41 frames to the pause and checked the narration against the previous stereo mix sample for sample. Removed the burning stove and wide kitchen shot. The cut follows Russell and Bela to the figure under the table, then pulls back on “inilah” to show the hovering figure. Checked the changed dialogue and ending by ear, sampled the edited picture, and verified the native caption, motion keys, 43 shot durations, source gaps and all 12 links. The five earlier internal spacing exceptions remain.

## Part 2 — Russell and Bela escape

Replaced the hovering doorway shot with Russell turning and the two of them running out of the house. Timed the exit to the final aside. Removed the surrounding title flashes and moved the fade to the exterior shot. The two new source gaps are 8.008 seconds each. The 44-shot sequence retains the first 41 shots, all audio and captions. Reviewed the end in a temporary FilmCraft preview and verified the saved project and links.

## Part 2 — Original escape audio

Paused the narrator in the silence after “dan inilah” and moved “lho” later by 84 frames. Russell calls to Bela before they run outside. C1 shows “Ayo, Bela! Ayo!” during the call. The original dialogue and escape sounds play for 3.712 seconds at normal speed over the retimed pictures. Checked the native caption, cut boundaries, final mix and retained narration. All 44 picture durations and both 8.008-second escape source gaps pass. The earlier five internal spacing exceptions are unchanged.

## Part 3 — Police interview through Kelvin’s hand

Cut Part 3 to the recorded narration, ending on Kelvin correcting his fingers. Preserved every frame of A1 and inserted six breaks for the original film. Added 15 Indonesian captions, Kelvin and Frank labels, shot-specific exposure adjustments and motion keys. The last two shots use a slow push toward the hand and a pullback on the correction.

Reopened the saved 5,107-frame sequence and verified all 80 picture durations, uninterrupted picture coverage, source spacing including the Part 2 join, 12 media links and unchanged surrounding sequences. Sampled every cut and midpoint in the first picture pass, checked revised framing on selected shots and listened to the dialogue edits and ending. The final revision has not had a continuous real-time viewing. No final export. See [Part 3 cue sheet](Script/PART_3_EDIT_PLAN.md).

## Part 3 — Normal playback speed

The owner ruled out speeding up footage. Use normal speed first and apply slow motion only when needed for coverage. Replaced all 28 accelerated shots, recut the party setup around the balloon and Bela’s phone call, and restored the finger correction and crack to normal speed. The approved narration is unchanged. The two added film sounds and the longer reaction at the speech add 179 frames overall.

The saved Part 3 runs 5,286 frames (3:40.47). Of 82 shots, 68 play at 100%. The remaining 14 fill the shortage of source footage between the toast and the hand reveal. Verified the 2–4 second durations, 8–10 second source gaps including the Part 2 join, continuous picture, normal audio speeds, 16 subtitles, unchanged surrounding sequences and all 12 media links. Compared the isolated narration sample for sample, listened to revised cues and checked the picture at cut boundaries and intermediate frames. No final export. See the [Part 3 cue sheet](Script/PART_3_EDIT_PLAN.md).

## Part 4 — Frank’s house and the escape

Edited the standalone Part 4 sequence in FilmCraft and left Part 3 and all other sequences unchanged. The owner chose to keep the 8–10 second source gaps. Bela raises the small case in the wide shot, followed by Ursula and Russell reacting. The narrator carries the return of the pistol. The picture moves into the sleeping household during the line about keeping the family safe. The hallway cut now shows Bela running, then the figure that looks like Ursula. The final reaction at the food court fades over seven frames.

The section runs 6,771 frames (4:42.41), with 89 shots, 44 film sound cues and 18 Indonesian captions. Of the picture clips, 69 run at normal speed and 20 use slow motion for coverage. The approved VO matched sample for sample after removing the film intervals from the isolated A1 check. Reviewed the mix in sections and checked the revised gunfire. The final stereo mix peaked at −6.0 dBFS. No continuous silence of one second or more was detected at −50 dB.

Checked the temporary whole-section preview at shot boundaries and intermediate frames, then checked the revised lens and hallway passages separately. Verified continuous picture, 2–4 second finished shots, 8–10 second source gaps from Part 3 through the final shot, 12 online media items, subtitle intervals and the saved native project. Full-speed viewing of the complete cut remains for owner review. No delivery export. See the [Part 4 cue sheet](Script/PART_4_EDIT_PLAN.md).

## Part 1 — Bedtime and the closet

Reviewed and recut the dedicated sequence with FilmCraft CLI 0.21.0. The parents now turn toward the door during the goodnight passage, and the framing settles on Bela. The first pause lets Bela ask for Vulchy and her mother offer Teddy. The second carries her goodnight over the bedroom pan and her follow-up call over the closet. Added matching Indonesian subtitles, kept the three name graphics and refined the lighting and motion on the night shots. The ending uses the sound of the door and Bela’s reaction before the yellow flare.

The owner explicitly left the Opening unchanged and deferred its join to Main Edit. Part 1 now ends at source 239.739 s, 218 frames (9.092 s) before Part 2. The other timelines are unchanged. Updated the Part 2 cue sheet’s incoming gap only. See [Part 1 cue sheet](Script/PART_1_EDIT_PLAN.md).

Verified 1,351 continuous frames (56.348 s), all 15 picture durations, internal source gaps, normal or slower picture, normal-speed film sound, 12 online links and unchanged surrounding sequences after reopening. The isolated narration matched the prior 2,286,284 stereo sample frames in order. Checked narrator silence throughout all three captions and listened through the mix in sections. The final preview measured −20.9 LUFS and −5.6 dBFS peak. Reviewed cut boundaries, intermediate frames, native subtitle renders and the ending. Continuous real-time viewing remains for owner review. No delivery export.

## Part 2 — Rehearsal, lunch and escape

Rebuilt Part 2 in FilmCraft CLI 0.21.0. The owner approved moving the contact-lens and glasses sentences ahead of the scar and showing the floating shoes during the pause after “tiba-tiba.” The scar now lands in close-up, followed by the parents’ reactions. Ursula stays onscreen through the late-return explanation. At lunch, Bela answers her mother, the compass rattles and the view drops below the table. The film shows the spin and cuts away from the drop. The shoes appear once, then Bela looks up and the woman’s eyes and mouth change. Bela asks to leave and closes the door. The escape uses Russell’s call, two running shots and the original last “lho.” Kept the morning card, stove fire and source title lettering out.

Verified continuous picture, 44 shot lengths, all 43 internal source gaps, the 9.092 s incoming and 8.008 s outgoing gaps and normal or slower playback. Checked film sound, caption silence and the full A1 sample sequence against the prior edit after restoring source order for comparison. The temporary stereo mix measured −20.7 LUFS integrated and −4.3 dBTP. Listened through the cut and rechecked the changed sound cues. Inspected sampled frames across every shot and the adjusted cut edges. This was a sampled picture review. The other nine timelines and all 12 media links remained unchanged. Saved Part 2 at frame zero. No delivery export. The Opening join remains deferred to Main Edit.

See the [Part 2 cue sheet](Script/PART_2_EDIT_PLAN.md) for exact source intervals, the A1 map, subtitles and sound cues.

## Part 3 — The closet, the toast and Kelvin’s hand

Revised the standalone Part 3 sequence with FilmCraft CLI 0.21.0. Reframed Bela in the car and the bedside exchange. Timed Ursula’s heels to the floorboards, held the floating figure in a wide shot and let the bedroom light go out on screen. Kelvin’s reaction leads into the hand on the closet door. Russell picks Bela up before the party comes into view. Cleaned the dialogue edges and separated the toast from the guests’ answer. Kept one second of silence as the guests disappear. The rolling glasses lead into the empty room. The final camera move follows the palm into the full finger reveal and the correction plays at normal speed.

Reopened the save at frame zero. Verified all 5,286 frames of continuous V1, the 82 shot lengths, 81 internal source gaps and both joins (8.008 s and 9.927 s). Kept 69 shots at normal speed and slowed 13 where the available coverage ran short. The 7,495,488 isolated stereo narration sample frames matched the prior edit exactly. The seven pauses, two character labels, nine other timelines and 12 online media links stayed intact. Checked all 16 captions for narrator silence. Listened through the mix in sections and rechecked changed cues. The temporary stereo mix measured −20.9 LUFS integrated and −4.9 dBTP. Sampled every shot in the full picture preview, then checked revised passages and adjacent sequence edges separately. Continuous real-time viewing remains for owner review. No delivery export.

See the [Part 3 cue sheet](Script/PART_3_EDIT_PLAN.md) for picture, dialogue and sound timing. Updated only the incoming boundary in the [Part 4 cue sheet](Script/PART_4_EDIT_PLAN.md).

## Part 3 — Dialogue spacing and Kelvin’s fingers

Recut Part 3 in FilmCraft CLI after the owner requested the dialogue and hand corrections. Matched the source boundaries of all 39 original sound clips to their picture shots. Kept the seven party excerpts at normal speed with 8.008–9.968 seconds between them. The guests ask for a speech, Bela encourages Russell, and Russell ends with “it is everything to me.” Removed the separate toast and reply audio and their shared caption. The narrator resumes 60 frames earlier over the party. Also matched the bedroom whisper, Russell’s question and the hiding game to their shots. Took out a short flash of the downstairs scene at the end of the lift.

Bela looks toward the hand before a tight view of all six digits at 3:30.043. That angle is softer in the film than the raised hand that follows at 3:34.005. Changed the first view from 32.63% to 80% and kept the snap at 100%. The earlier written script differs from the recorded ending. The approved WAV determines the spoken cues.

Reopened the project with Part 3 active at frame zero. Verified 82 continuous shots over 5,226 frames, 72 at normal speed, 10 slower, no speedups, all 81 internal picture gaps and the 8.008 s and 9.927 s joins. Checked the party audio source gaps separately, full-speed dialogue sync and narrator silence for all 16 captions. The 7,495,488 stereo narration sample frames matched the previous save exactly in source order. The stereo preview measured −20.9 LUFS integrated and −4.4 dBTP. Listened through in sections, inspected samples from every shot and checked revised passages and both neighboring edges separately. This was a sampled picture review. All 12 media links remained online and the other nine sequences were unchanged. No delivery export.

See the [Part 3 cue sheet](Script/PART_3_EDIT_PLAN.md) for the exact timing.

## Part 3 to Part 4 — Continuous party scene and Part 4 corrections

Removed only the seven-frame outgoing dissolve from Part 3 in FilmCraft CLI 0.21.0. Kelvin fixes his fingers and swings Bela among the balloons in the same room. The direct cut leaves 238 source frames (9.927 s). Tested the handoff in a temporary nested sequence. Main Edit and the other seven timelines are unchanged.

In Part 4, restored normal-speed picture and matching film sound for Bela’s fall and Frank’s gunfire. Recut Frank’s offer, the conversation at his house and the hallway reactions. Removed brief alternate angles at the balloons, outside the house, at the lamp and during the attack. Rebalanced action sound under the narrator, cleaned up dialogue boundaries with level keyframes and checked the Indonesian captions. Moved the first VO clip six frames earlier to give Bela’s protest room. All later narration starts remain unchanged.

Reopened the saved native project on Part 4 at frame zero. Verified 6,771 continuous picture frames, 89 shots of 2.002–3.962 s, 8.008–9.968 s source gaps, 71 normal-speed shots and 18 slower shots. All 44 film sound clips match picture source and timeline boundaries. All 7,273,266 stereo narration sample frames matched the approved sequence in order. The 18 captions have no narration overlap. The mix measured −21.9 LUFS integrated and −6.0 dBTP, with no silence of one second or longer at −50 dB.

Listened to the mix in sections, rechecked the revised sound and compared the saved mix and join against the previews. Checked the full picture preview using frame samples from every shot, additional frames around the edits and native-size subtitle previews. This was a sampled picture review. All 12 links are online. No delivery export.

See the [Part 3 cue sheet](Script/PART_3_EDIT_PLAN.md) and [Part 4 cue sheet](Script/PART_4_EDIT_PLAN.md).

## Part 4 — Blur and KOPLOK ending

Added two native feathered Gaussian blur masks. The first covers Frank’s head on the floor at 233.024–234.151 s. The second expands with the burst at 237.070–239.656 s. Checked all 89 affected frames in temporary previews and inspected selected frames at native size. The intervening reaction shot remains clear.

Removed source frames 3600–3610 of the VO from A1 to keep the second “Koplok”. The original WAV remains untouched. The black card with centered white **KOPLOK** begins at 281.448 s and lasts 36 frames. Checked the saved mix against the previous mix sample for sample on both sides of the removed take. Verified that the final 24 frames are silent.

Reopened the native save on Part 4 at frame zero. Verified all 89 film excerpts, the 9.927 s Part 3 join, all 44 film sound selections, the unchanged captions, the other nine sequences and 12 online media links. Duration is now 6,784 frames (282.949 s). Updated the [cue sheet and Part 5 source range](Script/PART_4_EDIT_PLAN.md). No delivery export.

## Part 5 — From breakfast to the ritual

Cut Part 5 in FilmCraft CLI 0.21.0 against the recorded narration. The breakfast conversation leads into the tunnel, the compass, the ball pit, the ocean and the car door. Added editable RUTH and LOIS introductions, selective exposure and motion adjustments, 46 synchronized film sound clips and 22 Indonesian subtitles. The sequence ends on the figure in the UV light, leaving the team's reaction for Part 6.

Reopened the saved project on Part 5 at frame zero. All 99 shots play at 100% for 2.002–3.962 s. Source gaps are 8.008–9.968 s, including the 9.635 s join from Part 4. The 6,865 frames (286.328 s) have continuous picture. All 7,615,608 stereo narration sample frames match the original timeline in order. The mix measured −21.3 LUFS integrated and −4.3 dBTP with no silence of one second or longer at −50 dB.

Listened to the complete mix in sections and rechecked the revised passages. Inspected sampled frames from every shot, extra frames around the cuts and reveal, and native-size title and subtitle previews. Compared the saved mix and the temporary nested Part 4 join with their previews. Verified all 12 media links and the nine other sequences. No delivery export.

See the [Part 5 cue sheet and Part 6 source range](Script/PART_5_EDIT_PLAN.md).

## Part 5 — Playground, escape and ritual recut

Reworked the exchange about Frank with Bela’s reaction, Russell’s answer and the falling blocks. Matched the double behind the net, Russell’s catch and the car latch to the recorded narration. Restored the playground ambience and the search through the crowd. The overhead table now appears on “lingkaran.” The impact follows “dan seketika.” The original dialogue, footsteps, whispers and switch to UV lead into the last line. The glowing figure remains visible for 3.003 s, including 1.752 s of breathing after the narrator stops.

Saved and reopened Part 5 in FilmCraft CLI 0.21.0 at frame zero. Verified 7,097 continuous picture frames (296.004 s), 98 shots at 100% lasting 2.002–3.962 s, and gaps of 8.008–9.968 s including the 9.635 s handoff from Part 4. The 12 narration clips reproduce all 7,615,608 original stereo sample frames in order. All 48 film cues match their picture boundaries. The 24 Indonesian captions stay within film sound and clear of narration. The mix measured −21.3 LUFS integrated and −4.3 dBTP.

Listened through the mix in sections and checked the changes and nested Part 4 handoff separately. Inspected frame samples across all shots, additional cut and reveal frames, and native-size graphics and subtitle previews. Picture review used frame samples. All 12 media links were online and the other nine timelines were unchanged. Part 6 still has no picture. No delivery export.

See the [Part 5 cue sheet](Script/PART_5_EDIT_PLAN.md) for timings and the next eligible source range.

## Part 5 — Narration and picture timing

Moved “selesai makan” to Bela turning toward the play area. Russell now looks up before the compass insert. The double, Other Mommy in the tunnel, Bela turning away and the slide precede Russell’s catch. Ursula’s phone reaction follows the whole line. Retimed the ocean, car, Ruth’s introduction, the walk to the shore, the conversation with Bela, Lois’s entrance and the ritual. The original impact follows “dan seketika” and the UV figure appears on “datangnya si makhluk.”

Saved Part 5 in FilmCraft CLI and reopened it at frame zero. Verified 7,012 continuous frames (292.459 s), 99 shots of 2.002–3.962 s and source gaps of 8.008–9.968 s including the 8.133 s Part 4 join. Ninety shots play at normal speed. Nine use picture-only frame blending. All 7,615,608 approved narration sample frames remain in order at normal speed across 13 clips. All 49 original sound clips match the picture at normal speed. All 29 Indonesian captions stay clear of narration. The mix measured −21.2 LUFS integrated and −3.1 dBTP.

Listened through the mix in sections and rechecked changed audio and the Part 4 handoff. Inspected frame samples throughout the sequence, additional frames around edits and retimed movements, and native-size titles and captions. Verified the saved mix and the temporary nested join against their previews. All 12 media links are online. The other nine timelines are unchanged. Part 6 still has no picture. No delivery export.

See the [Part 5 cue sheet](Script/PART_5_EDIT_PLAN.md) for timings and the next eligible source range.

## Part 6 — Lois, the confession and the bathroom

Cut Part 6 in FilmCraft CLI from the team’s reaction to the UV figure through Bela’s refusal and the throw. The return home uses the door, water and mirror sounds before the family exchange. The confession stays with Ursula and Bela. Ruth’s warning leads to the scar on the double’s back. Bela’s refusal plays in the original sound immediately after “tiba-tiba”.

Reopened on Part 6 at frame zero. Checked 6,282 continuous frames (262.012 s) and 80 shots of 2.002–3.962 s. Source gaps run from 8.008 to 9.968 s, including the 8.008 s handoff from Part 5. Sixty-nine shots play at normal speed and eleven use picture-only frame blending. All 7,155,148 stereo narration sample frames match the original A1 render in order across eight clips. The 40 A2 clips match their source picture at normal speed. All 22 Indonesian subtitles sit inside film sound without narration. The mix measured −20.7 LUFS integrated and −3.3 dBTP.

Listened to the mix in sections and rechecked changed passages and the nested Part 5 handoff. Reviewed sampled frames across every shot, denser samples of retimed motion and the ending, and all native caption renders. Checked the saved mix against the preview and tested the join in a scratch sequence. The other nine timelines and all 12 online media links are unchanged. Part 7 still has narration only. Main Edit remains untouched. No delivery export.

See the [Part 6 cue sheet](Script/PART_6_EDIT_PLAN.md) for exact clip timing and the Part 7 source window.

## Part 6 revision — arrival, confession and refusal

Moved “Setibanya di rumah” to the doorway and resumed narration over the tools on the table. Kept the film score audible after Russell’s whisper. Returned shots 50 and 51 to normal speed. The standalone “Koplok” now has the same 36-frame white-on-black card as Part 4. The second use remains in the sentence. Split the final subtitle so “Tidak!” lands on Bela’s shout.

Verified 6,282 frames of coverage, including 80 movie excerpts at 2.002–3.962 s and one graphic. All source gaps are 8.008–9.968 s including the Part 5 join. Seventy-one shots run at 100% and nine use picture-only slow motion. The nine A1 clips reproduce all 7,155,148 original stereo sample frames in order. The 41 A2 clips are at normal speed. All 24 subtitles fall inside film sound clear of narration. The mix measures −20.7 LUFS integrated and −3.3 dBTP.

Listened to the changed passages and the Part 5 join. Checked the full preview for picture coverage, sampled the cuts and compared the title with Part 4 at native size. Reopened on Part 6 at frame zero and compared the saved mix and nested join with the previews. All 12 media links are online. The other nine sequences are unchanged. No delivery export.

See the revised [Part 6 cue sheet](Script/PART_6_EDIT_PLAN.md).

## Part 6 — Ursula’s shoulders

Used FilmCraft CLI 0.21.0 to blur the blood across Ursula’s shoulders and the base of her neck in 16 shots from 140.641 to 204.037 s. The 39 feathered masks follow her movement, including the head turn and the moment Bela pulls away. The blood on her cheek and hands remains visible. The [Part 6 cue sheet](Script/PART_6_EDIT_PLAN.md) lists the affected frames.

Compared all 867 targeted frames against the original in temporary previews and visually checked sampled frames, including close-ups at native resolution and the cuts back to Bela and Russell. Verified the full 6,282-frame sequence in sections. The original picture edits, speed, grading, KOPLOK card, subtitles, media links and other nine sequences are unchanged. All 80 shots and the Part 5 join retain their approved timing and source gaps. Reopened the saved native project on Part 6 and verified the stereo mix against the previous mix sample for sample. No delivery export.

## Part 7 — Bela’s question

Cut Part 7 in FilmCraft CLI 0.21.0 from the bathroom aftermath through Ursula’s last look. Left the original film audible for the hand on the tub, Bela’s refusal, the impact and her memory of her friends. Added five Indonesian dialogue captions and continued the tracked shoulder blur in the doorway and hug.

The owner chose Bela’s question in white on black. It plays in two beats over the approved narration before the cut back to Ursula. The recorded VO ends on her plan to invent a story about the scar. Closing and Main Edit remain unchanged.

The 1,849-frame sequence runs 77.119 s. Verified all 24 movie selections (2.002–3.962 s) and source gaps (8.008–9.968 s), including 8.050 s from Part 6. Only four Christmas shots use picture-only slow motion. Reconstructed A1 sample for sample. The stereo mix measures −20.8 LUFS integrated and −5.2 dBTP. Checked the full preview for gaps, sampled every cut, listened to the mix and verified the nested join. Reopened at Part 7 frame zero and verified the saved mix and all 12 media links. No delivery export.

The [Part 7 cue sheet](Script/PART_7_EDIT_PLAN.md) records the cuts and the next eligible source window for Closing.

## Part 7 — Narration over the Christmas scene

Removed both question graphics at the owner’s request. The movie now stays on screen as the narrator describes Bela’s question. Recut the last six shots from 54.388 s, including the close-up of the scar, Bela looking up, her parents together and Ursula’s final expression. The lights, scar and reaction use pronounced picture-only slow motion to fit the available frames. The [updated cue sheet](Script/PART_7_EDIT_PLAN.md) gives the exact timings.

Verified continuous picture over 1,849 frames. The 25 movie shots last 2.002–3.962 s and the source gaps are 8.008–9.968 s, including the Part 6 join. The saved stereo mix matches the previous version sample for sample. The dialogue subtitles, shoulder masks, other sequences and final source OUT at frame 122044 are unchanged. Reopened at Part 7 frame zero. No delivery export.

## Part 7 — Smoother Christmas scene and original end title

The owner chose the original OTHER MOMMY end title for the last words to keep the strict source gaps. It begins at 73.949 s on “akan mengarang cerita” and ends before any credit. The question stays in the narration only.

Replaced the 8–9% optical-flow shots. Bela pointing, Ursula touching the scar and Bela’s reaction now play at 100%. The four other moving Christmas shots run at 53.66–65.96% with frame blending. The ending retains the 1,849-frame runtime and the previous stereo mix, verified sample for sample after reopening. All 25 clips and the Part 6 join meet the duration and spacing rules. The other nine sequences are unchanged. No delivery export.

See the [Part 7 cue sheet](Script/PART_7_EDIT_PLAN.md) for the revised cuts and the new source window in the credits.

## Part 7 — Temporary black ending

Replaced the original OTHER MOMMY title with an editable Black Video clip for the final 76 frames (73.949–77.119 s). Ursula’s final look cuts straight to black. Verified all 76 frames, the unchanged stereo mix and the 24 remaining movie excerpts including the Part 6 join. The [Part 7 cue sheet](Script/PART_7_EDIT_PLAN.md) records the revised source OUT. No delivery export.

## Closing — Family at dusk

Cut nine licensed Pexels shots to the existing 28.111-second Closing mix at the owner’s request. The family holds hands on “hubungan keluarga”, the wave breaks on “menyakitkan” and a gull flies into the sunset as the sign-off fades to black. Each shot runs 2.461–3.712 seconds at 100%. No additional source-film excerpts or stock sound.

Reopened `Other Mommy 2026.fcproj` on Closing at frame zero. Verified the picture, sample-identical stereo mix, temporary Part 7 join and all 21 linked files. Part 7 and Main Edit remain unchanged. The media manifest includes the nine new sources. Its older unlinked 1080p movie entry remains missing. See the [Closing cue sheet](Script/CLOSING_EDIT_PLAN.md) for timing, review coverage and license links. Ready for owner review. No delivery export.

## Opening — Tunnel to the ball pit

Kept the tunnel hook and its zooms. Cut the picture three frames before the end of the hook audio to remove a stray angle. The 48-frame impact and original narration mix stay in place. Rebuilt all 12 narrated shots in forward source order, following Bela through the playground to the bedroom and ending on her hand reaching for the toy. The larger title settles on the second hit and fades into Part 1.

The owner approved one source-time reset at the end title into the family dance. It supersedes the earlier pending join. All 14 Opening excerpts play at normal speed for 2.002–3.962 s. All 13 internal source gaps measure 8.008–9.968 s. Verified the temporary nested join, the unchanged 2,432,430-frame stereo mix, all 21 online links and the other nine sequences after reopening. FilmCraft is saved on Opening at frame zero. See the [Opening cue sheet](Script/OPENING_EDIT_PLAN.md) for review coverage. Main Edit is unchanged. No delivery export.

## Opening — Escape and PRF MOVIE

Replaced the tunnel with the owner’s 11:41–12:03 escape. The hook follows the film’s timing under the approved exception for shot lengths and gaps. Nine editable 17-frame flashes replace the original lettering and soundtrack. The eight letters of PRF MOVIE appear individually and the last flash emphasizes the complete name. The existing CC0 brass hit lands on each flash and the earlier scare.

The approved narration now runs over paired shots from Parts 1, 2, 4, 3, 6 and 7. Jumps between parts were approved for this montage. All twelve narrated shots run at 100% for 2.085–3.545 seconds with 8.008–9.968 seconds of unused source between shots within each pair. Both Belas appear on “bertukar tubuh”. Kept the transition, narration mix, 16-frame pause, OTHER MOMMY / 2026 title and approved reset to Part 1.

Saved and reopened Opening at frame zero. Checked all nine impacts, temporary Part 1 join, identical post-hook audio, all 21 linked files and the other nine sequences. See the [Opening cue sheet](Script/OPENING_EDIT_PLAN.md) for timings and review coverage. Ready for owner review. Main Edit is unchanged. No delivery export.

## Opening — PRF MOVIE on the transition hit

Replaced the empty black hold at frames 528–580 with the complete two-line PRF MOVIE graphic in Avenir Next Heavy. White letters on black continue the alternating hook cards. The name lands with the existing brass hit, settles over seven frames and stays visible until the narrator and bedroom shot begin at frame 580.

Reopened the native project and verified that the new V2 graphic is the only timeline change. Checked all 52 transition frames for coverage, sampled the native picture on both cuts and listened through the transition. All 3,109,106 stereo sample frames matched the prior Opening. All 21 linked files remain online. Main Edit and the other sections are unchanged. No delivery export.

## Main Edit — Opening through Closing

Assembled all nine sections as full linked video and audio nests, with nine chapter markers. Saved and reopened Main Edit at frame zero. Duration is 23:29.491 (33,794 frames). All individual timelines remain unchanged.

Matched the closet to daylight, dipped into the police lights, kept the party swing and bathroom throw continuous and added movement through KOPLOK and the UV reaction. The Closing begins with 12 additional frames of the existing mist shot before the greeting, leaving the full piano and narration mix in sync. Preserved the approved black under Part 7’s last line.

Checked all eight joins, the six required inter-part source gaps, picture coverage, sampled overlays and masks, and the entire stereo mix against the individual sequences. See the [Main Edit cue sheet](Script/MAIN_EDIT_PLAN.md) for timings and review coverage. No delivery export.

## Part 2 — Other Mommy faces the viewer

Recut shots 35–40 around Bela’s question. At 01:46:00 the view snaps into Other Mommy’s smile with the film’s original crack. The linked Main Edit carries the hit at 03:47:00. See the [Part 2 cue sheet](Script/PART_2_EDIT_PLAN.md) for the shot and sound timings.

Reopened the native project and checked the 45 shots, both joins, captions, narration, close-up and stereo mix. Part 2 still runs 3,051 frames. Main Edit remains at 33,794 frames. No other sequence changed. No delivery export.

## Part 2 — Original profile distortion

Replaced the added close-up with the requested sideways camera move, the face distorting in profile and Bela turning away. The original movie picture and sound run together at 100% through the hit at Part 2 frame 2544, Main frame 5448. The preceding reactions and the cut to the hall preserve the source gaps. See [Part 2](Script/PART_2_EDIT_PLAN.md) for the revised cuts.

Checked the edited passage, removed an extra frame of the next angle after Bela’s turn, listened through the question and the narrator’s return and checked the nested picture and audio. FilmCraft CLI 0.21.0 reopened Main Edit with all active media online. The 44 Part 2 shots, 43 internal gaps and two adjacent joins pass. The captions, narration, other sequences and project duration remain unchanged. No delivery export.

## Part 2 — Axe Gang dance and LHOOO....

Moved the escape ahead of the dance by tightening the final four shots to 48 frames each. Their original source ranges and the gap to Part 3 are intact. Replaced Russell’s call and subtitle with a 74-frame Kung Fu Hustle dance and its music after “dan inilah.” A 25-frame white LHOOO.... graphic on black covers the last VO clip. All narration, other timelines and chapter positions remain unchanged.

FilmCraft CLI 0.21.0 consolidated only the dance into two editing assets after the initial stream produced black frames on direct seeks. Checked sequential playback, direct seeks, the spoken punchline and the transition into Part 3 after reopening. The complete Part 2 audio measured −20.6 LUFS integrated and −4.3 dB true peak. All active links are online. The earlier unused 1080p inventory entry remains missing. Source and rights status are in the [Part 2 cue sheet](Script/PART_2_EDIT_PLAN.md). No delivery export.


## YouTube 1080p delivery — Other Mommy 2026

Exported [the complete Main Edit](Final/Other%20Mommy%202026%20-%20PRF%20Movie%20-%20YouTube%201080p.mp4) with FilmCraft CLI 0.21.0. All nine sections are included, including the revised Part 2 ending. The project stays unchanged. The file is local and has not been uploaded.

- 23:29.493 MP4, 3,085,919,203 bytes, 33,794 frames. H.264 High, 1920 × 1080 progressive, 24000/1001 fps, Rec. 709, yuv420p. Scale to fit preserves all of the 1920 × 870 image with 105 pixels of black above and below. Software encoding used CRF 12, maximum render depth and quality, 12-frame keyframe interval and embedded picture captions. Average video bitrate was 17.13 Mbps.
- AAC-LC stereo at 48 kHz and 384 kbps. Export normalization targeted −16 LUFS and −1.5 dBTP. The decoded file measured −16.0 LUFS integrated, 6.1 LU loudness range and −1.4 dBTP. Audio and video durations differ by 2 ms.
- The entire file decoded without errors. Compared audio against the full reference mix, listened to selected passages and inspected sampled frames, including the first and last, all chapter joins, graphics, blur masks, captions and the dance. Verified that the brief darkness in Part 1 is the original closing closet door. FilmCraft reported no offline media or warnings. The inventory still lists the unused missing 1080p source. The active 4K source and all project links were online.
- The [Part 2 source note](Script/PART_2_EDIT_PLAN.md) still applies. Commercial reuse rights for the Axe Gang excerpt and music remain unverified.


## Other Mommy 2026 — Reframed

Saved a separate [FilmCraft project](Other%20Mommy%202026%20-%20Reframed.fcproj) with Main Edit active. The [picture cue sheet](Script/REFRAMED_EDIT_PLAN.md) records all ten requested windows, the revised source timing and the additional zoom per shot. The approved native project and previous YouTube MP4 are unchanged.

- Reframed 316 shots. Held 29 silent-picture reactions and action details at 86.49–93.06% speed within the original edit points. Twenty use frame blending. Nine containing internal cuts use frame sampling to avoid mixing adjacent shots. The 10:38–10:41 passage retains its existing speed. No timing changes to film dialogue, the PRF MOVIE flashes, dance, titles, captions, masks or VO.
- Reopened the copy via FilmCraft CLI. Verified all 33,794 timeline frames by duration and placement, all 438 required source gaps and the 23 linked media paths. Checked selected renders across the ten windows, every chapter join, the facial distortion and blur masks, plus motion samples at the revised cuts. Full stereo PCM comparison matched all 67,655,588 sample pairs. An older unused 1080p movie remains absent from the inventory check.
- No new delivery video, upload or copyright check. The [Part 2 note](Script/PART_2_EDIT_PLAN.md) about unverified commercial rights to the Axe Gang picture and music still applies.


## Reframed 480p test export

Exported [the full 480p test MP4](Final/Other%20Mommy%202026%20-%20Reframed%20-%20480p%20Test.mp4) locally using FilmCraft CLI 0.21.0 from Main Edit in `Other Mommy 2026 - Reframed.fcproj`. Both native projects and the 1080p delivery are unchanged. No upload or platform check.

- 23:29.493, 218,629,740 bytes. H.264 High, 854 × 480 progressive, 24000/1001 fps, Rec. 709, yuv420p, CRF 19. Average video bitrate 1.05 Mbps. Scale to fit retains the widescreen picture and burned captions. AAC-LC stereo at 48 kHz and 192 kbps measured −16.0 LUFS integrated and −0.6 dBTP.
- All 33,794 frames decoded successfully. FilmCraft reported no warnings or offline assets. Checked selected frames including both ends, all eight joins, titles, captions, dance, masks and reframed sequences. Compared full stereo timing to the 1080p delivery and listened to the hook handoff, Part 2 ending and final sign-off. The inventory still lists an older missing 1080p movie that neither project uses.


## Reframed picture revision after the 480p test

Updated [Reframed](./Other%20Mommy%202026%20-%20Reframed.fcproj) on Main Edit. The [earlier native project](./Other%20Mommy%202026%20-%20480p%20Test%20Source.fcproj) retains the cut used for the 480p test. The original project and both MP4s are unchanged. [Current cue sheet](Script/REFRAMED_PICTURE_RECUT.md).

- Addressed the ten requested ranges covering 16 minutes. Changed 316 picture clips. Ten shots taken from outside the indicated ranges now play under the Opening narration. Adjusted two internal montage cut points. The source gaps remain strict outside the previously allowed Opening exceptions. The 24 newly slowed reactions or details outside the Opening use 85–90.2% picture speed. Short boundary fragments of one to five frames retain their original framing.
- Reopened through FilmCraft CLI 0.21.0. Verified all 438 required gaps, every regulated duration and all 23 links. Compared all 67,655,588 stereo sample pairs against the previous mix and confirmed a match. Inspected the montage, the two revised cuts, the hand detail, the black pause and selected picture frames in every range including the face change, shoes and masked action.
- No new delivery video or upload. The 480p test is the previous picture edit. No platform result exists for this revision.

## Reframed — slow motion during narration

Updated [Reframed](./Other%20Mommy%202026%20-%20Reframed.fcproj) on Main Edit and kept the [previous cut](./Other%20Mommy%202026%20-%20Before%20Narration%20Slow%20Motion.fcproj). The [timing sheet](Script/NARRATION_SPEED_EDIT_PLAN.md) records source windows, shot lengths, speed changes and gaps. The original project and existing MP4s are unchanged.

- All 311 narrated picture shots use slow motion. 168 run at 40% throughout narration, 140 need a higher rate and three use shorter windows in Part 2. The PRF MOVIE hook, film dialogue, captions, blur masks, graphics and black holds retain their timing. The first Closing overlap runs at the same 40% as the coastline beneath it.
- Reopened in FilmCraft CLI and checked all 438 required gaps, including six part joins. Regulated shots stay within 2–4 seconds. All 23 linked assets are online. The inventory still lists an older unused 1080p source as missing.
- Verified the full stereo mix sample for sample and spot-checked picture, including the scar, compass, shoes, escape, hand snap, protected shots and Closing fade. Duration remains 23:29.491. No new video export or upload.

## Reframed slow motion — 480p test export

Exported the [full 480p slow-motion test](Final/Other%20Mommy%202026%20-%20Reframed%20-%20Slow%20Motion%20-%20480p%20Test.mp4) from Main Edit in [Reframed](Other%20Mommy%202026%20-%20Reframed.fcproj) through FilmCraft CLI 0.21.0. Range 0–33,794 frames, OUT exclusive. The native projects, 1080p delivery and earlier 480p test are unchanged. No upload or platform check.

- MP4, 23:29.493, 196,482,245 bytes. H.264 High at 854 × 480 progressive, 24000/1001 fps, yuv420p, Rec. 709, CRF 19, 920 kbps average video bitrate. Scale to fit preserves the widescreen picture. Captions are burned in.
- AAC-LC stereo at 48 kHz and 192 kbps. Decoded samples match the earlier 480p test. Integrated loudness was −16.0 LUFS with a true peak of −0.6 dBTP.
- FilmCraft reported no warnings or offline media. All 33,794 frames decoded. Spot-checked the ends, all eight chapter joins, the hook, the Part 2 escape, overlays, blur and Closing. The dark closet shot at 01:57.33–02:00.00 runs about 1.17 seconds longer in darkness than in the previous test because of the slow motion. The earlier unused 1080p movie remains absent from the inventory.
