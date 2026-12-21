# PRF MOVIE opening hook

Start on a moment that makes the viewer want to know what happens next. Cut between the action and **PRF MOVIE** appearing one letter at a time. Leave the question unanswered. Hit the full name once more, hold it through the end of the sound, then cut directly to the first narrated shot.

Use this pattern for new or replacement hooks across films. The [mandatory rules](MANDATORY_RULES.md#opening-hook) define the exception for the hook. The [film recap workflow](FILM_RECAP_WORKFLOW.md) governs the rest of the Opening. Preserve any more specific owner instructions.

## Choose the scene

1. Search the entire current film. Compare candidate moments for a clear first image, a change the viewer can understand without narration, and an unresolved consequence. A quiet discovery, an interrupted confession or a narrow escape can all work.
2. Watch and listen beyond each proposed cut. Give the viewer enough time to recognize the situation before the first flash. Use the short returns to show what changes. End on a decision, reaction or threat before the answer. Protect the ending and avoid revealing the twist.
3. Use one coherent passage when possible. If the film already intercuts title flashes, measure their boundaries and replace the lettering and original impacts. Otherwise, choose natural cuts in the action and build the same rhythm with native cards. Keep moving footage and its linked sound at 100%. Choose a different moment if an essential line or gesture gets chopped.

## Set up FilmCraft

Use the official FilmCraft CLI for all project edits. The [editable starter](../Branding/Hook/PRF%20Movie%20Hook.fcproj) contains one Opening sequence, ten range markers for the movie, nine letter flashes, a final hold and a marker for narration. **The ten empty picture and dialogue ranges are intentional.** They play black and silent until filled. The only linked media is [the shared impact](../Branding/Hook/unfa-braam-647712.flac). Keep the two files together when transferring the starter. Check the [Branding media inventory](../Branding/media/manifest.json) on another workstation.

- **New project, matching settings.** Use `file.saveAs` to create a working project in the new film's folder at an unused path. Reopen that project and verify its media links before editing. Leave the shared starter untouched.
- **Existing project.** Preserve the latest saved work and take a recovery copy. Use the chart below to build or replace only the hook in Opening. Reuse an existing copy of the channel impact when available. Preserve the approved VO, captions outside the hook, film title, other sequences and manual changes. If the new hook changes the start of narration, move the following picture, audio, graphics, captions and automation together. Check any existing Main nest and chapter timing.
- **Different frame rate or canvas.** Keep the film's sequence settings. Convert each absolute boundary once with `round(reference_frame × 1001 / 24000 × target_fps)`, using the exact target rate. Subtract adjacent converted boundaries for lengths. Share each boundary between the outgoing and incoming clips. Scale and reposition the typography to fit the new image. Review the full word at its largest size.

Inspect the current project and sequence for IDs and tracks. With `timeline.place`, use the marked timeline IN, the selected movie source IN and the slot length. Use overwrite placement (`insert=false`) with sequence matching off. Fill **V1** with film picture and **A2** with its matching natural sound. Reserve **V2** for the cards, **A3** for the impacts, **C1** for Indonesian dialogue subtitles and **A1** for the approved narration mix. Adapt track names to the working project.

## Timing chart

The reference is **1920 × 870, 24000/1001 fps, 48 kHz stereo**. Every number below is a local Opening frame. OUT is exclusive. Choose fresh source IN and OUT points for each film. The action runs to frame 528 (22.022 s) including flashes. Narration starts at frame 580 (24.191 s).

| Slot | Film picture and sound | Following card | Text | A3 gain to start |
| --- | --- | --- | --- | ---: |
| 01 | 0–172 | 172–189 | P | −11 dB |
| 02 | 189–205 | 205–222 | PR | −13 dB |
| 03 | 222–240 | 240–257 | PRF | −12 dB |
| 04 | 257–280 | 280–297 | PRF M | −11.5 dB |
| 05 | 297–314 | 314–331 | PRF MO | −12.5 dB |
| 06 | 331–351 | 351–368 | PRF MOV | −11.5 dB |
| 07 | 368–393 | 393–410 | PRF MOVI | −11 dB |
| 08 | 410–436 | 436–453 | PRF MOVIE | −10 dB |
| 09 | 453–484 | 484–501 | PRF MOVIE, punch in | −8 dB |
| 10 | 501–528 | 528–580 | PRF MOVIE, hold | −9 dB |

For a continuous passage with matching source and sequence rates, try the chosen start plus each slot's timeline offset. This skips the source beneath the cards. Review the resulting cuts and adjust the source selections for the new film. Keep the sequence of cards and hits intact. If a source beat needs a different boundary, move the card and hit together and log the revised timing. Keep any extra scare or action sound specific to the new scene.

## Lettering and sound

- Build each card with an opaque full-frame shape and editable text. Alternate near-black letters on off-white for odd flashes and the reverse for even flashes. Use `#060606` and `#EEEEEC`. Keep **PRF** on the first line. Grow **MOVIE** beneath it. Keep each letter fixed as the next appears.
- The reference uses Avenir Next Heavy, left aligned, tracking −40. The first baseline is at (80, 417) with size 531 and the second at (80, 810) with size 490. Check the actual font, line spacing and edges after rendering. On flash nine, scale to 106%, 102% and 104% at frames 484, 488 and 500.
- Start the [channel brass impact by unfa](https://freesound.org/people/unfa/sounds/647712/) on the first frame of every card. Use the shared CC0 recording from its onset. Each short hit lasts 17 frames including a six-frame constant-power fade out. Remove competing film hits. Keep dialogue intelligible and subtitles inside the action windows. Balance the gains against the new scene and narration.
- On frame 528, show **white PRF MOVIE on black** with the transition bam. Set scale to 104% at 528, 101% at 531 and 100% at 535. Hold through 579. The impact runs 528–576, including a 16-frame fade out. Keep the name visible through the four quiet frames at 576–580.
- At 580, cut straight to the first narrated picture with A1. Leave no blank frame or additional pause. The film's own title belongs to its separate Opening edit. The [Other Mommy cue sheet](../Other_Mommy_2026/Script/OPENING_EDIT_PLAN.md) shows the approved example. Its source times, narration montage jumps and later title reset are film-specific.

## Review

1. Record each slot's source and timeline IN/OUT, gap, finished duration and speed, plus card text, hit frame and narration IN in the film's Opening cue sheet. Mark the hook exception. Check standard duration and spacing during narration and across later joins.
2. Inspect the frame before, first frame, last frame and frame after every card. Check for stray source letters, empty slots, clipped type, subtitle overlap, unintended black, repeated frames and spoilers.
3. Listen through the action, all ten hits and the narrator's first words at normal speed. Check for doubled impacts, clipped dialogue, clicks, clipping and unintended silence. Verify the VO mix against the approved recording.
4. Follow the [section review](FILM_RECAP_WORKFLOW.md#13-review-each-section-in-the-saved-native-project). Reopen the saved film project, verify its media and record the actual checks in its work log. Refresh the film's manifest if dependencies changed. Keep previews temporary and export a delivery only on request.
