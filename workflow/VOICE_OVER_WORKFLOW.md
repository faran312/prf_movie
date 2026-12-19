# Voice-over editing workflow

This is the global detailed VO workflow, with historical examples from *The Sacrifice Game*. Read [MANDATORY_RULES.md](MANDATORY_RULES.md) first. Use the current film's recordings and approved decisions when applying the process, from raw takes to approved VO masters. Historical settings are starting points, not fixed defaults for every voice.

For the complete process through footage editing, subtitles, section reviews, and Main Edit assembly, follow [FILM_RECAP_WORKFLOW.md](FILM_RECAP_WORKFLOW.md). This file remains the detailed audio runbook.

## 1. Organize the session and verify the connection

| Location | Contents |
| --- | --- |
| `Raw/` | Original recordings. Keep their filenames and audio intact. |
| `<Film> - Voice-Over.scraft` | SoundCraft session with one named track per recording. |
| `Final/` | Approved audio exports, such as `VO OPENING.wav` and `VO PART 1.wav`. |
| `Backups/` | SoundCraft session backups, when present. |

1. Open the exact session with SoundCraft MCP `open_session` and verify it with `inspect_session`. Check the path, sample rate, tracks, and missing-media report. A responding headless MCP can still be looking at an empty or different session.
2. Reopen the latest saved session before editing or exporting. When the owner has made manual edits, confirm the new clip positions or lengths are present. If those edits are still unsaved in the desktop app, get them into the saved session before working from the headless copy.
3. Import each recording as a separate track and name the track after the file. Order the Opening first, then the numbered parts. Each part starts from **0:00** on its own track in the shared session so it can be reviewed and exported on its own.
4. Verify the saved session links to the recordings in `Raw/`. A default SoundCraft save can create managed WAV copies in `Audio Files/`. In this project, the AAC sources were relinked to relative paths such as `Raw/VO PART 1.m4a`. Use the application's supported media-linking commands and verify their current parameters. Test the relink by saving, reopening, and rendering before removing redundant copies. If the available native tools cannot perform the relink, report the limitation and retain the referenced media until it is resolved. Preserve the original recordings and any media the session still references.

## 2. Clean the takes and set the initial timing

### Cut low-level noise and distracting breaths

1. **Isolate the part and inspect the spaces between phrases.** Listen to the raw take or an isolated preview. Use the waveform and short-window RMS to locate room tone, inhales, mouth noise, and handling noise. Check each candidate in the context of the surrounding words. Keep breaths that carry the phrasing and protect quiet consonants, syllable onsets, and word tails.
2. **Preview an automatic pass for quiet gaps.** In Slip mode, select the intended track and time range. Run `edit.strip_silence_preview` with explicit `tracks`, `start`, and `end` and inspect the ranges it would keep. Start near **−46 dBFS** and raise the threshold only after checking quiet speech. This project used **−46 to −40 dBFS**, a **220 ms** minimum quiet interval, and **80 ms before / 125 ms after** padding around retained audio. Apply the validated settings with `edit.strip_silence` in `strip` mode. An inhale can sit above the threshold and still need a manual edit.
3. **Clear an isolated distracting breath manually.** Zoom in and mark the sample range from just before the breath starts to just after it decays. Leave enough of the neighboring phrase edges for full consonants and tails. Use `edit.select` with the one track, the `start` and `end` samples, and `exact: true`. Then use `edit.clear` on that same range in Slip mode. The breath becomes a gap at its original position.
4. **Turn down breaths that should remain audible.** When a breath can be isolated and the phrase benefits from retaining it, split at its two edges with `edit.separate`. Apply a small relative reduction with `clip.gain` and `delta_db` on the isolated clip, then listen at the normal mix level. If the sound blends into a word, keep the full word and review that edge before committing a cut.
5. **Check the transitions at normal speed.** Play from the end of the preceding phrase through the start of the next. Check for a chopped consonant, an abrupt drop to silence, or a click. Compare the retained clips’ source offsets and timeline positions with the state before cleanup. Audition any proposed fades and record the clip IDs and sides you change. In this project, the owner asked to remove the fades added during the polish pass, and the pre-existing fades were preserved.

### Identify and remove bad takes

1. **Find candidates by content.** Look for false starts, abandoned sentences, repeated lines, wrong names or facts, and retakes after a stumble. Use word-timestamped transcription to find likely duplicates, then confirm both passages in the actual audio. A transcript can repeat a word at a segment boundary, and a long quiet gap can be intentional.
2. **Choose the take that fits the story and delivery.** Compare each candidate with the script and its neighboring lines. Keep a complete performance with the intended wording, clean pronunciation, and a tone that connects to the rest of the narration. Preserve intentional ad-libs. Mark any uncertain choice for review.
3. **Clear only the rejected take in Slip mode.** Record the time range and the clip IDs you are retaining. Select the rejected material with `edit.select` using explicit track and sample boundaries, then use `edit.clear`. For a retake spread across several clips, start at the first rejected clip and end at the last rejected clip. For a retake inside one clip, place the boundaries after the preceding good phrase and before the first word of the keeper. Check the next line immediately after the cut.
4. **Set the pause after the retake separately.** Keep the raw recording available for recovery. Once the surviving lines are confirmed, apply the approved pause with `edit.move_clips` as described in the pacing section. In Part 6, two versions of the same paragraph were on the timeline. The first ended with Doug arguing with Maisie, and the script names Jude. The six clips of the earlier take were cleared, the later take was kept, and the new transition was set to **0.65 s**.

### Set initial timing

After the initial take cleanup, the owner asked for gaps longer than **3 seconds** to be capped at **3 seconds**. Later pacing reviews set different lengths for selected story beats. To shift a track to **0:00**, move all its clips together by the negative of the first clip’s start and check the relative gaps. To reset playback, set the edit and timeline selections to zero and use Return to Zero. Reopen the session to verify the cursor.

## 3. Stabilize the voice with editable track effects

Render a temporary preview of each track in isolation before tuning it. Check integrated loudness, peak, and the level of quiet material. SoundCraft’s `engine.plugins` lists the available plugins and parameter IDs. Use `mix.insert` to add them and `mix.insert_params` to tune an existing insert.

| Order | SoundCraft insert | Role and settings used here |
| --- | --- | --- |
| 1 | `eq_7band` | Roll off rumble with a **68–76 Hz** high-pass filter. Make small corrective EQ moves if the voice needs them. |
| 2 | `expander_gate` | Attenuate low-level room tone. Measured room tone in raw gaps was about **−62 to −54 dBFS**. Final expander thresholds were about **−39 to −32 dB**, tuned per take. Check consonants and word tails when adjusting the attack, hold, or release. |
| 3 | `compressor` | Stabilize speech levels with a **2.3:1** ratio, **9 ms** attack, **115 ms** release, and thresholds around **−23 to −21 dB**. |
| 4 | `de_esser` | Soften sharp sibilance. This project used **6.2 kHz** and limited the reduction to **2.8 dB**. |
| 5 | `trim` | Match the perceived level across recordings after EQ and dynamics. |
| 6 | `maximizer` | Catch peaks. The track insert ceiling was **−3 dB** and the isolated renders measured about **−5.9 dBTP**. |

These settings describe this project. Tune a new film against its own recordings. Here the isolated stereo monitoring renders were matched to about **−20.4 LUFS**, with room for music and effects in the later film mix. Check before and after at comparable speech levels so louder makeup gain does not hide a rise in room tone. Keep the inserts editable and verify they are active after reopening the session.

## 4. Review pacing one part at a time

1. **Render a temporary processed preview.** Make only the selected part audible for the bounce, then reload the saved session to restore the original mute and solo settings. Keep previews separate from approved exports and remove the temporary audio after analysis.
2. **Measure the preview and raw take with librosa.** Read the preview at its native sample rate with `librosa.load(..., sr=None)`. Use roughly **20 ms RMS windows** with a **5 ms hop**. With `librosa.effects.split`, use a fixed amplitude reference and compare quiet boundaries near **−38, −42, and −46 dBFS**. Use SoundCraft clip boundaries for sample-accurate edit positions. Check for full-scale samples and estimate true peak with oversampling. Cross-correlate retained speech against raw audio when an export sounds early or late. Recheck surprising shifts with a longer window because a short voiced sample can match an adjacent pitch cycle.
3. **Transcribe and read the words around each outlier.** For Parts 4–8, the processed preview was transcribed locally in Indonesian with MLX Whisper using word timestamps. Use the language of the recording and check names against the film’s script. Treat the word times as approximate and the SoundCraft clip edges as exact. Compare the sentence on each side of a gap, especially around a reveal, scene change, or continuation of the same thought.
4. **Propose individual pause targets.** Part 1 and Part 2 used about **1 second** for their selected long gaps. The transcript-based pass used about **0.40–0.55 s** within the same beat, **0.60–0.85 s** for a change of focus, and **0.90–1.20 s** where a reveal or transition needed more room. These were editorial choices, adjusted to the narration. Record the current timestamps, proposed lengths, and reasons so the owner can review them.
5. **Inspect abrupt joins separately.** Compare the waveform and transcript against the raw take. In Part 4, a **38 ms** hole split *melamar*. In Part 7, a **28 ms** hole split *sehingga*. In both cases the timeline and source gaps were the same length, so the missing samples were restored by extending the left clip to the right clip’s start. In the Opening, several short fragments were reconnected from the raw take and the following pause was then shortened. Preserve intentional retake cuts throughout.

### Apply and check approved pause edits

For each accepted pause, convert the target seconds to samples. Compute `shift = target samples - current gap samples` and move **every following clip on that track** by that amount using `edit.move_clips` with explicit clip IDs in Slip mode. Process the gaps in timeline order. This keeps the original source offsets, clip lengths, and other gap lengths. Use `edit.trim_clip` for a verified raw-audio repair where an adjacent clip needs to extend into a gap.

Compare the edited track with the state from before the edit. Verify the requested gaps, the source offsets of the retained audio, the insert settings, and the other tracks. Save, reopen, and confirm there is no missing media. In this project the owner reviewed the saved session before each final export and sometimes made additional manual changes. Use the latest saved version for the export.

## 5. Export the approved track

1. Reopen the latest saved session and confirm the intended part and active inserts. Temporarily isolate that track for the render.
2. Use `file.bounce_mix` with `format: "wav"`, `bit_depth: "32f"`, and the native session sample rate. Render from `start: 0` to `end` at the last clip’s end sample. Set `normalize: false` and `dither: false` to preserve the approved mix. The native rate in this project is **48 kHz**.
3. For mono narration, verify the render’s channels. SoundCraft produced two bit-identical channels for these tracks. The final mono WAV retained one channel sample-for-sample and preserved the WAV metadata. Preserve both channels when the render contains genuine stereo.
4. Verify the staged file before publishing it in `Final/`. Check the WAV codec, channel count, sample rate, frame count, duration, and clipping. `afinfo` or an equivalent audio reader can independently verify the file. Keep a recoverable copy when replacing a prior export. Reload the saved session to restore its mute and solo state and clear the temporary render.

## Current handoff

The Opening and Parts 1–8 have been reviewed and exported as **48 kHz, 32-bit float mono WAVs** with the stabilization effects applied.

| Export in `Final/` | Verified duration |
| --- | ---: |
| `VO OPENING.wav` | 0:54.85 |
| `VO PART 1.wav` | 0:44.33 |
| `VO PART 2.wav` | 2:31.43 |
| `VO PART 3.wav` | 2:45.18 |
| `VO PART 4.wav` | 2:48.20 |
| `VO PART 5.wav` | 2:45.29 |
| `VO PART 6.wav` | 2:38.94 |
| `VO PART 7.wav` | 2:34.19 |
| `VO PART 8.wav` | 2:03.21 |
