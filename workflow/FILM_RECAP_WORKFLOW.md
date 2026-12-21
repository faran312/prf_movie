# Film recap production workflow

This is the global film-recap production workflow, with historical examples from *The Sacrifice Game*. Apply it using the current film's own script, recordings, footage, reference, and approved decisions. Read [MANDATORY_RULES.md](MANDATORY_RULES.md) first; its current owner requirements take precedence over historical examples and tool suggestions below.

The detailed SoundCraft procedure is in [VOICE_OVER_WORKFLOW.md](VOICE_OVER_WORKFLOW.md). The pacing evidence is in [IQ7 Video Breakdown and Edit Plan.md](../Reference/IQ7/IQ7%20Video%20Breakdown%20and%20Edit%20Plan.md). Read both before continuing an existing project.

Global workflow centralized on 19 December 2026. Production examples and handoff descriptions below record the historical reference project, not the current state of every film. Read the current film's work log for its latest state.

## Mandatory video-editing rules

For every new or replacement Opening hook, follow the [PRF MOVIE hook workflow](OPENING_HOOK.md) and its [approved scope](MANDATORY_RULES.md#opening-hook). The general rules below apply outside that exception, including narrated coverage, original-film excerpts, Closing and joins in Main Edit. They take precedence over historical examples. Retain any explicit owner decisions specific to the film.

1. **Each selected movie-picture excerpt must target 2–4 seconds, with a maximum of 4 seconds in the finished timeline.** Check each excerpt individually; a compliant average does not excuse a longer excerpt. Count its complete visible duration, including fades and any slow motion, freeze, extension, or repetition.
2. **Leave 8–10 seconds of unused source-movie time between consecutive selected excerpts.** Calculate this from the previous excerpt's source OUT to the next excerpt's source IN: `8 s <= next_source_in - previous_source_out <= 10 s`. This is a source-selection gap, not black or silence inserted into the edit. Example: after selecting source `10:00–10:03`, the next selection starts between source `10:11` and `10:13`.
3. Apply both checks repeatedly, including the last excerpt of one section and the first excerpt of the next. Do not bypass the source gap by splitting one continuous source passage into adjacent clips, using another video track, or repeating the previous excerpt. Slow motion is permitted to extend usable coverage as described below, but must still satisfy both the finished-duration limit and the actual source-range gap.
4. Use normal playback speed by default. Never speed up movie footage. Trim or reselect at 100% first. Only if the 8–10-second source gaps leave insufficient footage for the narration may you slow a suitable shot through FilmCraft CLI. Use the smallest slowdown needed. Preserve the approved VO's speed, pitch, and timing. Keep each finished shot within 2–4 seconds including fades. Choose film dialogue and action that resolve within the limit.
5. Record source IN/OUT, actual source gap, timeline IN/OUT, finished duration, and playback speed in the cue sheet. Quantize boundaries using the actual rational frame rate and check the resulting seconds, not rounded timecode labels alone. Verify both rules before accepting a section and again in final Main order.

This update changes the editing workflow; it does not itself request retrospective changes to approved timelines or delivered videos.

## 1. Establish the inputs and project locations

Use the film's existing folders. The arrangement used here is shown below. Replace the film and section names for the next production.

```text
<Film>/
  <Film>.fcproj
  FILM_RECAP_WORKFLOW.md
  Movie/
    movie.mp4
    id.srt
    <approved illustrative images>
  Script/
    <narration script>.md
  Voice-Over/
    Raw/
      VO OPENING.m4a
      VO PART 1.m4a
      ...
    Final/
      VO OPENING.wav
      VO PART 1.wav
      ...
    <Film> - Voice-Over.scraft
    VOICE_OVER_WORKFLOW.md
```

1. Locate the exact native projects, raw recordings, latest approved exports, script, source movie, source subtitles, and reference notes.
2. Preserve original recordings and source footage. Keep cleanup, timing, and effects editable in the native sessions.
3. Reuse `Raw/` for the original recordings and `Final/` for approved VO masters. Check the media links before removing any redundant managed media folder.
4. Keep analysis audio, contact sheets, short test renders, and scratch projects in the operating system's temporary directory. Record temporary dependencies when a handoff needs them.
5. Review the latest owner instructions and manual edits. Carry those changes into the working session before applying another pass.
6. Record filenames, source duration, resolution, rational frame rate, sample rate, channels, and subtitle language. Store a source fingerprint when comparing versions.

Use a short work log to record the current section, latest saved project, approved changes, unresolved choices, and pending exports. Other agents need the current decisions as well as the general method.

## 2. Verify native application access

### SoundCraft

Open the exact `.scraft` with `open_session`, then read `inspect_session`. Verify its identity, sample rate, track names, clip positions, inserts, mute/solo state, and media availability. Use `list_commands` to discover supported operations and parameter units.

### FilmCraft

Use the official FilmCraft CLI: `inspect project` and `exec sequence.inspect` to verify the project path, active timeline, media tree, settings, and dirty state; `commands` and `describe` to discover IDs and parameters. Apply edits through CLI `exec` or ordered `run` command scripts.

Create, save, reopen, edit, and export native FilmCraft projects through the official FilmCraft CLI. Use the desktop application for display, playback, and owner review as needed. A file with an `.fcproj` extension must be a project produced by FilmCraft. Verify a new project by reopening it and rendering actual imported footage.

Headless FilmCraft CLI and the desktop application may hold separate in-memory states. Reconcile the latest saved version and the owner's unsaved work before writing. After saving, verify the saved project and tell the owner which timeline to review. A successful headless save alone does not prove that an already open desktop window has reloaded it.

Discover IDs again in each project. Item, clip, caption, and track IDs in *The Sacrifice Game* are specific to that file. Inspect a batch's completed and failed operations before recovery because an ordered batch can stop after earlier edits have succeeded.

## 3. Prepare the voice-over session

Import each recording onto its own named track. Order Opening first, then the numbered parts. Each part runs from its own zero point in the shared SoundCraft session and can be isolated for export.

Before editing, retain a recoverable session version and inspect the clips' source offsets, lengths, and timeline positions. Separate these operations during cleanup.

| Operation | Timing behavior |
| --- | --- |
| Remove low noise or a rejected take | Clear the selected material in Slip mode and leave the surrounding speech at its existing positions |
| Shorten a pause | Move all following clips on that track by the calculated amount |
| Repair a cut word | Restore verified source samples by extending or reconnecting the adjacent clips |
| Start the part at zero | Move the whole track's clip group by the same offset |

### Remove low noise and distracting breaths

1. Listen to each quiet region between phrases. Inspect short-window RMS and the waveform to find room tone, inhales, mouth noise, or handling noise.
2. Preview strip silence on an explicit track and range. This project started near −46 dBFS and used settings between −46 and −40 dBFS, a 220 ms minimum quiet interval, and 80 ms before / 125 ms after padding around retained audio.
3. Check the proposed retained regions against quiet consonants, syllable starts, and word tails. Tune each recording independently.
4. Apply a validated strip-silence pass in Slip mode. Listen again for breaths above the threshold that need individual treatment.
5. Clear an isolated unwanted breath using exact sample boundaries. Leave enough room around both neighboring words. For a useful natural breath, isolate it and lower its clip gain until it sits comfortably in the phrase.
6. Play through every changed boundary at normal speed and check for clicks and truncated words.

A threshold locates candidates. Content and listening determine the edit. Keep the detailed selection and command procedure in the audio runbook at hand.

### Remove failed takes

Use the script and a word-timestamped transcript to locate repeated sentences, false starts, abandoned lines, and incorrect names. Listen to both versions and keep the complete performance that fits the surrounding delivery. Preserve intentional ad-libs.

Clear the rejected take with explicit clip IDs or sample ranges. Record the retained take and reason. Check the preceding phrase and the next line after the deletion. Set the resulting pause as a separate timing operation.

### Set the initial timing

The initial cleanup in this production capped long narration pauses at 3 seconds. Later semantic pacing reviews adjusted individual pauses. Treat the 3-second cap as the agreed initial pass for this production. Film-dialogue and reveal windows added during video editing can require longer holds.

Move all clips of a part together so its first playback starts at zero. Preserve their relative gaps during that move. Reset the transport and edit selection to zero separately when preparing the session for review.

## 4. Stabilize and polish the narration

Render an isolated temporary preview and measure its speech level, noise, peaks, and loudness. Match the perceived level across parts with editable track inserts. Confirm the processed voice retains its natural consonants and word endings.

| Insert order | Settings used in this production | Listening check |
| --- | --- | --- |
| Corrective EQ | High-pass around 68–76 Hz with small corrective moves | Clear rumble while retaining the voice's body |
| Expander/gate | Thresholds around −39 to −32 dB, adjusted per take | Room tone recedes and quiet syllables remain complete |
| Compressor | 2.3 to 1 ratio, 9 ms attack, 115 ms release, threshold around −23 to −21 dB | Stable phrases with natural emphasis |
| De-esser | Around 6.2 kHz with up to 2.8 dB reduction | Comfortable sibilance and clear articulation |
| Trim | Adjusted per recording | Consistent perceived level across parts |
| Maximizer | Track ceiling −3 dB | Controlled peaks with clean transients |

Raw room tone here measured roughly −62 to −54 dBFS. Isolated processed stereo monitoring renders were around −20.4 LUFS and −5.9 dBTP. These are production measurements. Measure a new voice and tune its own settings.

Compare before and after at comparable speech levels. Confirm the inserts remain active after saving and reopening. Use careful clip boundaries for smooth trimming. The owner requested removal of the fades added during the narration polish pass, so preserve the approved narration fade state when continuing this project.

## 5. Analyze narration quality and semantic timing

Use Python with librosa for numerical analysis and a word-timestamped transcription tool for context. Record the tool versions and analysis settings. Fetch current library documentation through Context7 before writing or changing library-dependent analysis code.

1. Load the preview at its native sample rate. Analyze the raw take as a comparison.
2. Measure RMS with approximately 20 ms windows and a 5 ms hop. Check quiet boundaries using a fixed amplitude reference near −38, −42, and −46 dBFS. Record the chosen reference with the results.
3. Measure peak, estimated true peak, clipping, finite samples, duration, and channel behavior. Use a loudness meter for integrated LUFS.
4. Transcribe in the recording's language with word timestamps. Parts 4–8 here used local MLX Whisper. Check names against the script because ASR can confuse Maisie, Jude, and Blackvale.
5. Read the sentence on either side of every suspicious pause. Identify continuation, focus change, scene change, reveal, or intentional source-audio opportunity.
6. Log the current gap, proposed gap, surrounding words, and editorial reason. Use exact SoundCraft sample boundaries for changes.

| Relationship between phrases | Pause scale used during this production |
| --- | --- |
| Continuation of the same beat | Approximately 0.40–0.55 seconds |
| Change of focus | Approximately 0.60–0.85 seconds |
| Reveal or scene transition | Approximately 0.90–1.20 seconds, extended when the scene needs it |

Some earlier Part 1 and Part 2 gaps were adjusted to about 1 second. Read and listen to the actual passage before choosing a target.

For an approved pause, calculate the change in samples.

```text
target_gap_samples = round(target_seconds × session_sample_rate)
shift_samples = target_gap_samples − current_gap_samples
```

Move every following clip on that track by `shift_samples`. Process gaps in timeline order and re-read the updated positions. Verify retained source offsets, lengths, inserts, and other tracks after the pass.

Investigate tiny holes inside a word against the raw source. In this production, holes inside “melamar” and “sehingga” were repaired by extending the left clip into verified missing source material. Preserve the boundaries of intentional retake edits. Use cross-correlation over a sufficiently long passage when an export appears shifted because a short voiced window can match a neighboring pitch cycle.

Save the edited SoundCraft session for owner review. Incorporate any manual timing adjustments before export.

## 6. Export approved individual VO masters

1. Reopen the latest saved session and check the intended part, inserts, and last clip end.
2. Isolate the part temporarily and bounce from zero to the last clip end.
3. This project's approved format is WAV, 32-bit float, 48 kHz, with normalization and dither disabled. The editable stabilization inserts are included in the bounce.
4. Check stereo output before conversion. These narration bounces contained two bit-identical channels, so one channel was retained sample-for-sample as a mono WAV. Preserve genuine stereo when present.
5. Verify the staged WAV's codec, channels, sample rate, frame count, duration, and peaks. Listen to its first words, changed joins, and last words.
6. Publish the approved master into the existing `Voice-Over/Final/` with its established name. Retain a recoverable previous version when replacing an export.
7. Restore the session's saved mute and solo state. Remove temporary previews after the required checks.

Export each approved section separately. Respect the owner's established sequence of native-session review followed by an export request.

## 7. Translate the reference into an edit plan

For a requested new script or narration rewrite, first follow [SCRIPT_WRITING_WORKFLOW.md](SCRIPT_WRITING_WORKFLOW.md) and [PRF_NARRATION_STYLE.md](PRF_NARRATION_STYLE.md). An editing-only task does not authorize rewriting approved narration.

Read the narration script, listen to the final VO, and inspect the relevant source scenes. Use the reference notes to choose coverage and audio handoffs.

The reusable reference pattern is **narrator setup → selected film line or action → narrator consequence**. A narrated explanation can continue over several pictures that supply the subject, evidence, geography, and reaction. A reveal can play in a VO gap before the narrator explains its result.

Build a cue sheet for each section before laying down the detailed cut.

| Field | What to record |
| --- | --- |
| Narration cue | Exact words and approximate word time in the approved WAV |
| Story beat | Current location, people, objective, change, and result |
| Picture evidence | Face, scar, object, sign, action, or reaction supporting the words |
| Source range | Movie source in/out and verified source frame rate |
| Mandatory source gap | Record the actual gap. Flag the approved hook boundaries. Otherwise check 8–10 unused source seconds from the previous OUT to this IN, including section joins. |
| Film-audio window | Selected line or event, complete ending, and available quiet VO gap |
| Timeline range | Local section in/out after any inserted time |
| Mandatory duration / speed | Record finished duration and speed. Check hook slots against the hook plan and other shots against the 2–4-second rule, including fades. |
| Text | Character label or film-dialogue subtitle and its timing |
| Transition | Continuous action, scene change, time jump, or section handoff |
| Review | Reason for the choice and any uncertainty requiring listening |

Treat source-movie time, VO-file time, local section time, and Main Edit time as separate coordinates. Update the mapping after each insertion.

Plan the pre-narration hook separately. Choose readable narration coverage within the mandatory 2–4-second duration and 8–10-second source-gap rules above.

## 8. Create dedicated FilmCraft timelines

Create Opening and one sequence per numbered part, plus Main Edit. Match the movie's actual geometry and rational frame rate and choose the intended audio sample rate.

For this film, sequences use 1920 × 820, 24000/1001 fps, square pixels, Rec. 709, and a 48 kHz stereo master. Probe the next film's source before selecting its settings.

Import the source movie and approved final VO files once into appropriate bins. Place the correct final VO in each dedicated sequence. Keep track names readable.

| Suggested section track | Purpose |
| --- | --- |
| V1 | Story footage and intentional black segments |
| V2 and higher | Graphics, cutaways, and layered still treatments |
| A1 | Narrator |
| A2 | Selected original film dialogue or action |
| A3 and higher | Approved ambience or music where needed |
| C1 | Indonesian subtitles for selected original film dialogue |

Inspect existing track contents before using these names. Preserve the working arrangement when continuing an established sequence.

Use frame-quantized picture boundaries and exact sample or tick timing for audio. FilmCraft reports 254016000000 ticks per second. At this film's frame rate, one frame is 10594584000 ticks.

```text
frame_duration_seconds = fps_denominator / fps_numerator
frame_ticks = ticks_per_second × fps_denominator / fps_numerator
timeline_ticks = frame_index × frame_ticks
audio_time_seconds = sample_index / audio_sample_rate
```

Keep frame indices and tick positions exact. Round only for display. Record timecodes with the sequence frame rate because `00:28:08` includes a frame field.

### Build the Opening hook before laying in narration

Follow [Opening hook](OPENING_HOOK.md) for the title sequence, sound, replacement footage and frame checks. Use the starter for a new project with matching settings. In an existing project, preserve the approved timelines and build the hook on a working copy. Keep the last PRF MOVIE card visible until the narrator and the first narrated picture enter together.

## 9. Cut the picture to the words and story

After the hook, enforce the mandatory rules above for every selected movie excerpt. Target 2–4 seconds, maximum 4 seconds in the edit, with an 8–10-second source gap between excerpts. Preserve these constraints while applying the story and continuity guidance below.

1. Establish the place and people when a scene begins. Give a return to a familiar location enough visual evidence to be understood.
2. Align named objects and characters with their first clear image. A spoken scar cue needs the scar to be visible. A speaker's name needs an identifiable face.
3. Cover a thought with the useful progression of subject, evidence, action, and reaction. Let the narration carry across motivated picture changes.
4. Preserve understandable screen direction and action continuity. Check the pose, gaze, gesture, and position at both sides of a cut.
5. Select film-dialogue turns and actions that resolve within the mandatory clip-duration limit. Do not extend the excerpt or use adjacent source fragments to preserve a longer exchange; choose another complete short cue or let narration explain the event.
6. End the section after a complete phrase, action, or reaction. Check that its last film line resolves and the next source sentence has enough room if included.

### Use slow motion when source-gap selection leaves insufficient coverage

The owner permits slow motion to make usable footage cover the narration when the mandatory 8–10-second source gaps limit the available selections. Choose a shot whose movement remains readable when slowed, and retime its picture through the official FilmCraft CLI. Keep the approved VO unchanged and avoid unintentionally retiming linked original film audio.

For example, 2 seconds of source at 50% speed yields 4 seconds on the finished timeline. This extends coverage without exceeding the mandatory 4-second maximum. Calculate the next source gap from the actual source OUT used by the slowed clip, not from its longer timeline duration. Record source IN/OUT, speed, finished duration, and next source gap in the cue sheet. Review motion quality, transitions, and narration alignment; choose another compliant shot if the slowdown is distracting or still leaves insufficient coverage.

### Check every edit for rough or confusing cuts

Generate source scene-change candidates and contact sheets, then inspect frames around the selected in/out points. In this project, lower scene-score thresholds around 0.12–0.17 helped find source cuts near planned edits. Motion and flashes can also trigger the detector.

Flag unexpected changes within roughly the first or last 11 frames of a chosen source range. Pay particular attention to 2–12-frame flashes, a brief alternate angle followed by the original focus, repeated coverage, same-angle jumps, clipped gestures, and cuts in the middle of a readable insert.

For each problem, choose the remedy that fits the scene.

- Adjust a continuous source passage within the 4-second finished-duration maximum and preserve the required source gaps on both sides.
- Move the edit to a real source cut with enough time to read the new angle.
- Select another useful reaction or detail shot.
- Remove an accidental source-cut fragment at the selected range edge.
- Only use slow motion if normal-speed coverage is insufficient. Keep original dialogue at normal speed and in sync.

Check the result at normal playback speed. A dissolve or slow-motion setting still needs a suitable underlying shot choice.

The Part 2 review established this as a whole-section check. Fix the reported timestamp, then inspect the remaining section for the same class of error, including its ending.

## 10. Give original film audio enough room

Choose a complete short exchange or event that advances the story and fits the mandatory movie-excerpt duration and source-gap rules. Listen to the actual movie because subtitle timestamps and ASR can be offset. A dialogue cue needs picture and sound from matching source time so visible speech stays in sync.

Find a verified quiet point in the approved narration. Split only inside that quiet interval. Keep the retained narration samples and their order, and insert the additional time needed for the film cue. Keep a mapping of VO source ranges to the new timeline positions.

For a gap that already contains sufficient quiet time, use the available interval. Calculate additional inserted time with a lower bound of zero.

```text
extra_time = max(0, required_window − available_quiet_time)
```

This guard prevents negative insertions and overlapping narrator fragments. Check narration coverage after every insertion for missing speech, duplicated source ranges, and overlap. Audio sample timing and picture-frame timing need explicit reconciliation at their boundaries.

Set film-dialogue gain by listening beside the narration and measuring the scene. Lower background sound as needed for intelligibility. Section mix levels in this production were adjusted per cue. Measure new material before selecting gains.

Use a pause or black transition when the story changes location, time, or focus. Part 1 used a requested 2–3-second fading-black pause before “Sementara itu.” Treat this as a motivated scene transition. At a section ending, let a useful original film line or action bridge toward the next part when it resolves cleanly.

## 11. Add subtitles and character introductions

### Original film dialogue subtitles

Show Indonesian dialogue subtitles when the narrator has stopped and selected original film dialogue is playing. Keep subtitle intervals inside that film-audio window and clear of narrator speech. Translate or correct the chosen line against the actual audio.

Use the source SRT as a lookup aid. Filter credits, advertisements, and unrelated entries before selecting captions. This film's SRT included unrelated gambling promotions around source 01:00:35–01:01:05 and entries near the end credits. Locate such material afresh for another film.

Create captions only for the chosen source lines. Recalculate their local sequence times after inserting a film-audio window. Check the first and last spoken syllable, reading time, line breaks, and screen placement across reaction cuts.

The working style here used bold Arial around 42 px, white fill, black outline around 2.5 px, centered near the bottom, and approximately 8% margin. Preview at the actual sequence size and adjust for readability and existing graphics.

In the Opening hook, keep Indonesian dialogue subtitles within the action windows. Clear them before every PRF MOVIE card and before the narrator enters. Follow any film-specific caption instructions.

### Character labels

Show the correct character clearly at the spoken introduction. Add a native text graphic near the name cue and hold it long enough to read the introduction. Use a consistent style and safe placement. Check its behavior across the following shot and its relationship to subtitles or the next character label.

A verified source frame hold can support an introduction when a readable still image is needed. Confirm the held source frame and inspect its entry and exit.

## 12. Handle requested illustrative cutaways

Use a cutaway when the narration and owner request supply its purpose. Match the visible person or object to the spoken trigger and return to the film at the next story cue.

Part 5 used the following approved choices.

| Spoken trigger | Approved picture |
| --- | --- |
| “Jadi kaya” | Raffi Ahmad |
| “Jadi populer” | Aldi Taher |
| “Jadi presiden” | Prabowo Subianto |
| “Jadi menteri” | Bahlil Lahadalia |

Download a complete image, verify that it decodes, and record the source, creator, license, and crop in the media item's Log Note. Reuse the existing asset folder. Review the image's actual dimensions because native scale settings can leave a large portrait cropped outside the useful area.

Reframe the face with motion scale and anchor controls. A portrait may use a blurred background duplicate with a sharp foreground image. Preview the exact cue frames and the return to story footage.

These particular people are decisions for this narration. Select the appropriate illustrative material for a different film's wording and approved edit plan.

## 13. Review each section in the saved native project

Work in sequence order and carry accepted improvements forward. Save the current dedicated timeline for owner review. Apply their timing or ending corrections before moving on or exporting a requested deliverable.

For a new agent's handoff, record what was changed, why, what was checked, and what still needs review.

- Check narration against the approved WAV and script, including all retained words and the last line.
- Check every source cut, its neighboring frames, and the continuity of picture and film audio.
- Verify the [hook and narration handoff](OPENING_HOOK.md#review) separately. Check each remaining movie excerpt's finished duration (target 2–4 seconds, maximum 4 seconds) and its 8–10-second source gap from the previous selection, including section joins. Record any violation and resolve it before marking the section compliant.
- Check that selected objects, faces, and reactions are readable at their narration cues.
- Check every original film-dialogue window and subtitle interval for sync and narrator silence.
- Check graphics, labels, images, black transitions, and the section's final action.
- Render a temporary whole-section preview and inspect audio samples, duration, peaks, and media availability.
- Listen and watch changed passages and joins at normal speed. Record the actual review coverage.
- Save, reopen, and verify the native state and media paths.

Keep the owner's latest decision in the work log. Part 4's ending was revised more than once, and the final accepted version was the tightened ending after “Ritus Setan.”

## 14. Build Main Edit from the approved sections

1. Open Main Edit and inspect all existing clips, track gains, and automation. Preserve a recoverable project version before replacing placeholders.
2. Place Opening, then Parts 1 through the last part as nested sequences with both video and audio enabled. Nesting carries each section's subtitles, graphics, effects, and mix into the assembly.
3. Place each new section exactly at the previous section's end using frame-accurate durations. Maintain zero source in and the intended full section range.
4. Inspect the Main Edit audio track for inherited attenuation or automation. In this production, an old A1 lane reduced early sections by 18 dB. Clearing its keys retained the evaluated fader value, so A1 also needed an explicit reset to 0 dB.
5. Compare a rendered Main Edit passage against its dedicated section mix. Confirm intended gain and channel behavior throughout all sections.
6. Add chapter markers named Opening and Part 1 through the final part at their exact starts.
7. Review every boundary with both picture and sound. Keep consecutive source-frame joins continuous. Use a short black dip when a genuine scene or time change benefits from it.
8. Address an audible sample discontinuity with the smallest suitable boundary treatment. This Main Edit used 6 ms audio dips at the eight joins, reaching −64 dB at the boundary and returning to unity. Verify that the treatment avoids audible loss of word endings or attacks.
9. Keep the final action and sign-off readable. This film ends with a two-second TAMAT card, closing footage, and a fade to black. Check that closing images are free of unwanted source credit text.
10. Save Main Edit, reopen the saved project, and prepare its playhead at zero for review.

### Frame mapping for the assembly

Record each section's duration in frames and calculate the next start as the cumulative frame sum. A section edit can change every later chapter position. Recalculate nested ranges and markers after a duration change.

| Section | Dedicated sequence frames | Main start frame | Approximate Main start |
| --- | ---: | ---: | --- |
| Opening | 1315 | 0 | 00:00.00 |
| Part 1 | 1245 | 1315 | 00:54.85 |
| Part 2 | 3934 | 2560 | 01:46.77 |
| Part 3 | 4377 | 6494 | 04:30.85 |
| Part 4 | 4442 | 10871 | 07:33.41 |
| Part 5 | 4442 | 15313 | 10:38.68 |
| Part 6 | 4267 | 19755 | 13:43.95 |
| Part 7 | 4122 | 24022 | 16:41.92 |
| Part 8 | 3335 | 28144 | 19:33.84 |

The saved assembly is 31479 frames at 24000/1001 fps, approximately 21 minutes 52.94 seconds. Displayed starts above use minutes and decimal seconds. The native frame positions are authoritative for this version.

VO WAV durations are shorter than several finished sections because original film-audio windows and story pauses extend the video timelines. Calculate both durations explicitly when validating a new film.

## 15. Verify the assembly and prepare delivery

Render temporary boundary previews and a full-length audio check. Check finite samples, peaks, channel layout, expected duration, and unintended silence. Compare the nested section mixes to their dedicated renders at matching times. Account for the intentional small boundary treatment when comparing samples.

Render representative subtitle, character-label, cutaway, end-card, and final-black frames from both the dedicated sections and Main Edit. Confirm that nesting carries the expected picture. Check every join for the last outgoing and first incoming frame, speech tails, source-audio continuity, black duration, and chapter position.

The latest assembly check included all eight boundary previews, full stereo audio verification, and representative overlay frames. Its measured sample peak was approximately −5.76 dBFS. These checks describe the performed verification. A complete normal-speed viewing of the combined timeline remains part of the owner's full-edit review.

After the owner requests final video delivery, inspect the current official export options and select a supported master format appropriate to the requested quality and use. Record container, video codec, profile, dimensions, frame rate, pixel format, audio codec, sample rate, channels, export range, and output path. A delivery video preset has yet to be selected for this project.

Stage the export, verify that it opens and contains the full intended timeline, check its audio/video streams and first/last frames, then publish it to the agreed existing destination. Keep review previews and approved delivery files identifiable by their purpose.

## 16. Native tools and operational lessons

The reference production used a portable CapCut handoff with instructions at `The_Sacrifice_Game/exports/capcut/README.md`. That optional package is not currently present in the workspace. Restore or recreate it only for a requested handoff task, and verify the current conversion/installation procedure before use. The historical conversion expanded Main Edit, bundled its media, preserved native audio in separate stems, and supplied an installer that rewrote media paths for the receiving computer. Its report distinguished structural and audio verification from playback verification in CapCut.

The commands below were used during this production. Discover their current parameter schemas before use and confirm the returned state after execution.

| Task | Native tool or command family |
| --- | --- |
| Inspect SoundCraft | `open_session`, `inspect_session`, `list_commands` |
| Clear or separate selected audio | `edit.select`, `edit.clear`, `edit.separate` |
| Preview quiet-region cleanup | `edit.strip_silence_preview`, `edit.strip_silence` |
| Adjust narration timing | `edit.move_clips`, `edit.trim_clip` |
| Edit narration processing | `engine.plugins`, `mix.insert`, `mix.insert_params`, `clip.gain` |
| Render narration | `file.bounce_mix` |
| Inspect FilmCraft through CLI | `inspect project`, `exec sequence.inspect`, `commands`, `describe` |
| Create and open timelines | `file.newSequence`, `sequence.open`, `sequence.settings` |
| Place and adjust footage | `timeline.place`, `timeline.trim`, `timeline.slip` |
| Organize tracks and mixes | `timeline.setTrack`, `sequence.addTracks`, `clip.audioGain` |
| Create dialogue subtitles | `captions.newTrack`, `captions.setStyle`, `captions.add`, `captions.setTimes` |
| Create and adjust graphics | `graphics.newText`, `graphics.set`, `effects.setParam` |
| Assemble nested sections | `sequence.nestSequences`, `timeline.place` |
| Reset inherited mixer automation | `mixer.clearLane`, then verify and set the track fader |
| Mark section starts | `markers.addChapter` |
| Save the native project | `file.save` |

### Required FilmCraft CLI

Use the official FilmCraft CLI for all FilmCraft edits and media exports, as required by the owner. Other editors, encoders, and remux tools must not replace this workflow. Inspect its installed help and command descriptions. This production used official 0.21.x application and CLI builds. Record the versions actually used for the next project.

The CLI can inspect projects, describe native commands, execute ordered commands, render frames, and export scratch previews. Inspect warnings, offline-media results, output frame count, and duration. Resolve reported failures before accepting a render.

### Relative media paths in scratch projects

FilmCraft can store media paths relative to the project location. A scratch project placed in another directory needs resolvable `Movie/` and `Voice-Over/` paths. Use supported relinking or temporary links to the real source folders. Reopen and render the scratch project to verify resolution. Retain a clear distinction between the scratch copy and the delivery project.

### Animated clips and source slips

Native effect keyframes can be stored in media coordinates. A source slip can change where an existing animation appears. Inspect the keyframe mapping and reapply the intended timing after a slip. Preview the first frame, fade start, fade end, and last frame of a changed animated clip.

### Temporary analysis environment

Record Python and package versions, the transcription model, and hardware requirements. MLX transcription in this project used the local Mac GPU and a cached model. Keep model caches separate from project media. Fetch current documentation before changing analysis-library calls, and report missing dependencies accurately.

## 17. Handoff checklist for the next film or agent

- [ ] Exact native project and saved version identified
- [ ] Latest owner edits and review decisions incorporated
- [ ] Original media preserved and links verified after reopening
- [ ] One independent SoundCraft track per VO section
- [ ] Noise, breaths, failed takes, and repaired word edges checked by listening
- [ ] Pause choices supported by transcript and story context
- [ ] Stabilization inserts active and narration fade state checked
- [ ] Approved individual WAV masters verified in `Final/`
- [ ] Dedicated FilmCraft timelines cover every section
- [ ] Faces, objects, evidence, and action match the narration
- [ ] No movie shot exceeds 100% speed and each slowdown fills a verified coverage shortage
- [ ] The Opening uses the [PRF MOVIE hook](OPENING_HOOK.md) or the owner's chosen alternative. All action slots are filled, impacts align with the lettering and the full card holds until the VO.
- [ ] Outside the documented hook exception, every selected movie excerpt targets 2–4 seconds and is no longer than 4 seconds after retiming/fades
- [ ] Outside the documented hook exception, consecutive movie excerpts have 8–10 seconds of unused source time between previous OUT and next IN, including Main section joins
- [ ] Slow motion used to extend narration coverage preserves VO timing, stays within 4 seconds per shot, and uses actual source ranges for the 8–10-second gap check
- [ ] All sections checked for rough cuts and accidental brief angle changes
- [ ] Film-dialogue windows preserve complete lines and speech sync
- [ ] Indonesian dialogue captions stay within narrator-silent windows
- [ ] Character labels and requested cutaways verified and credited
- [ ] Each section ending resolves and leads into the next beat
- [ ] Main Edit nested in order with exact ranges and chapter starts
- [ ] Main mix gain and inherited automation verified
- [ ] Every section boundary checked in picture and sound
- [ ] Saved project reopened and temporary renders verified
- [ ] Review coverage, pending decisions, and export status documented

For the next production, begin with its own script and media inventory, then work through audio preparation, approved VO export, section editing, owner review, and Main Edit assembly in that order. Update this runbook when a new verified improvement becomes part of the process.
