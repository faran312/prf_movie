# Film recap editing reference

Two IQ7 recaps analyzed as finished edits. The comparison covers how the host compresses story information, how cuts relate to words and actions, and where the film's own audio takes over. The cue sheet records patterns another editor can reproduce with footage from a different film. The appendices give the original timecoded evidence.

| Reference | Film recapped | Downloaded master | Story narration in the recap |
|---|---|---:|---|
| **A** · [IQ7 upload](https://youtu.be/N-DArSZye8I) | [*Apocalypse Z: New World* (2026)](https://www.primevideo.com/detail/0NBVXAJ6EQW7OTHPOIWASZ9313) | 27:36.821 | ~00:55–26:38, **25:43** |
| **B** · [IQ7 upload](https://youtu.be/jS0wqCM3j2Y) | [*The Last House* (2026)](https://www.netflix.com/title/81914143) | 26:42.661 | ~00:55–23:25, **22:30** |

Timecodes are positions in the respective IQ7 upload. The feature listings identify the films. The upload timecodes, visual relationships, and measurements come from the two downloaded masters and their timed captions.

## How both edits handle narration and footage

| Operation | Reference A evidence | Reference B evidence | Reproducible construction |
|---|---|---|---|
| Carry a thought over several pictures | **17:07–17:28**, a radio explanation continues over the device, the group, individual reactions, and a wider view. Eleven checked interior spans have a **1.75s** median. | **02:11–02:20**, one host passage about the sealed exits cuts among multiple windows and people, then comes back to the front door. **13:59–14:07** uses equipment, plants, and people under continuous explanation. | Record one VO passage for the change in situation. Cover it with a sequence of current subject, evidence, and reaction. Change the angle inside the sentence. |
| Attach a word to a visible object or person | The family photo resolves into view around *foto* at **03:28.59**. Prit's graphic is visible at **04:33.30**, alongside the spoken name. | Ann's name is spoken at **01:20.00** and her identifier is visible by **01:20.20**. Around **05:49–05:52**, the spoken week cue aligns with a written **1 WEEK** graphic building over a tomato close-up. | Mark the named word and the first frame the sign, face, or object can be read. Use these as alignment points. Give the graphic its own duration across any intervening picture cuts. |
| Use the host to summarize and then leave room for the film | **01:39–01:43**, the father's instruction and Roberto's reply follow the host paraphrase. **17:29–17:34** and **17:55–17:59** preserve pieces of the radio exchange. | **02:06–02:11**, the host sentence opens a gap for an English exchange about the door. **18:50–18:57** preserves a subtitled exchange followed by monitor, room, and exterior footage. | Build an audio handoff as **host setup → selected source line or event → host consequence**. Set the source in/out from the actual exchange and maintain picture continuity through the switch. |
| Stop on an uncertainty cue and reveal the event before returning to VO | In the boat sequence the host leaves about **6.5s** between the end of the setup and the return. The close reveal falls inside that interval. | The wet-window sequence has about **4.4s** between the same kind of setup and return. The visitor is visible before the host identifies her. | End the spoken setup while the outcome is still pending. Preserve enough lead-in to see what the character is reacting to. Start the next clause when it can name the new information or consequence. |
| Let the picture carry the result at its own time | At **15:21–15:24**, the answer appears in the held chat screen before the host reaches the word *bot*. At **22:42**, the host gives Roberto's choice about **15s** before the rope descent appears. | Around **22:24–22:29**, Jason's action and its immediate reactions run during the VO gap. The host restarts around **22:29**, describing the release retrospectively. At **22:40–22:42**, the exit images coincide with the next spoken passage. | Mark the visible event separately from the spoken decision or explanation. The evidence can precede a phrase, coincide with it, or follow it. Record the offset as a property of the scene. |
| Make a time jump legible with before/after evidence | Around **02:39.5**, the host supplies the six-month jump, after which Roberto is shown on boat duty in uniform. | Around **13:53**, the VO supplies five years, the frame shows a matching time card, and the next shots show changed people, rooms, and equipment. | Pair the spoken time jump with the strongest available picture evidence of the new condition. A legible time card can mark the transition if the source provides one. |
| Finish the plot before addressing the audience | Around **26:38**, black **TAMAT**, then a waterfall and a sunset/car image under the host's closing observation. | Around **23:25**, black **TAMAT**, then framed film footage and illustrative inserts for a separate Q&A. At about **26:01**, the edit moves to the same sunset/car image for the closing observation. | End the plot on its final action, reaction, or location image. Treat any explanation addressed to viewers as a separate block with its own pictures and pacing. |

### What changes between the two edits

- **Geography and repetition.** A follows groups through several changing locations. It repeatedly uses travel, a wide, a device, or a listener to place or re-place the audience. B repeatedly returns to the same domestic spaces. The window, door, food, indoor plants, and visible changes to the people give those returns new information. The narration does the timekeeping.
- **How names enter.** A spaces several labels across different scenes and introduces people through their immediate function. B identifies the family as a group across **01:20–01:26**, after establishing Jason earlier. Both let some name graphics stay on screen over the next angle. A's sampled text is mostly small white lettering. B uses larger bold rounded text for the family.
- **How illustrative footage is used.** A briefly leaves the aircraft scene for a football aside at **10:03.67–10:14.75** and returns to the cabin before the next story clause. B's extended illustrated commentary is primarily **after** the end card. Its rounded inset frame links film clips and other illustrations into one visually distinct block.
- **How long the host stays after the plot.** From the approximate **TAMAT** marker to the end of each master, A has about **59s**. B has about **3:18**, including about **2:33** of framed Q&A and explanation before the common closing visual. A's feature storyline occupies roughly **93%** of its running time from the first plot clause to the card, and B's occupies **84%**. This difference changes the full-upload editing statistics.
- **How audio changes during a VO break.** Both include clearly quieter windows and short windows where the action or dialogue stays near the prior level. The master measurements establish the output. They leave the original dialogue faders, music levels, and automation undetermined.

## Comparable pacing and audio measurements

I used the same FFmpeg frame-change procedure on both original 1920×1080 downloads, scaled to **384 px** wide and using a baseline `scene` threshold of **0.26**. A detected span is the interval between successive score markers or a defined range boundary. Local frame checks separate picture cuts from flashes, rapid motion, and changes that leave the composition intact. [FFmpeg scene detection reference](https://ffmpeg.org/ffmpeg-filters.html#select_002c-aselect)

| Measurement | A · *Apocalypse Z* | B · *The Last House* |
|---|---:|---:|
| Full-upload detected spans | 640 | 927 |
| Full-upload mean / median span | 2.59s / 1.67s | 1.73s / 1.25s |
| Story-body detected spans | 605 | 890 |
| Story-body mean / median span | 2.55s / 1.62s | 1.52s / 1.21s |
| Story-body middle half of detected spans | 1.17–2.29s | 0.50–1.83s |
| Story-body spans after grouping detections ≤0.25s apart | 568 | 732 |
| Grouped story-body mean / median span | 2.72s / 1.71s | 1.84s / 1.46s |
| Annotated story beats / mean / median | 26 / 59s / 51s | 30 / 45s / 41s |
| Story-body caption tokens per running minute | 102 | 110 |
| Integrated loudness, full stereo master | −16.8 LUFS | −16.7 LUFS |
| Loudness range / decoded true peak | 7.0 LU / +0.4 dBTP | 6.9 LU / +0.6 dBTP |

Grouping retains the highest score in each run of adjacent detections separated by **0.25s or less**. This damps repeated frame-to-frame responses to a flash and can also merge genuine brief cuts. B's dark window sequence near **08:29–08:45** visibly alternates between different brightness levels while holding some of the same angles. The lower grouped average and median in B are a comparison of detected visual changes, with manual examples below to distinguish them from actual edit points. The full-upload means at thresholds **0.22 / 0.30** were **2.05s / 3.09s** in A and **1.48s / 2.04s** in B. These ranges are useful for interpreting the detector, with individual section timing anchored to the pictures.

| Selected story region | Start–end | Detected mean / median span |
|---|---|---:|
| A · Beach and outbreak | 00:55–02:38 | 1.47s / 1.56s |
| A · Boat, trade, recruitment | 02:38–08:33 | 3.38s / 1.83s |
| A · Madrid arrival and airport attack | 10:16–13:38 | 1.84s / 1.42s |
| A · Regroup, terminal, conversation | 13:38–17:07 | 4.02s / 2.00s |
| B · Storm, family, first attempts at exit | 00:55–02:44 | 1.65s / 1.50s |
| B · Week-one and week-two time compression | 05:49–07:25 | 1.96s / 1.58s |
| B · Five-year reveal and family status | 13:53–15:10 | 2.08s / 1.79s |
| B · Garage consequence, tunnel, and return | 17:38–19:54 | 1.56s / 1.25s |
| B · Flood and climax | 19:54–22:05 | 1.02s / 0.54s |

The annotated beats use changes in location, immediate objective, new evidence, or consequence. These are analysis marks. The body caption rates use tokens with bracketed effect labels excluded. They include short phrases from the film when the automatic captions captured them and use total running time, including pauses. Both body segments have **57 gaps of 3s or more between recognized word starts**. Caption gaps locate candidates for film audio or event holds. The clip itself establishes what was present.

| Selected audio handoff | Host window | Following film, action, or picture window |
|---|---:|---:|
| A · Phone | **−18.8 LUFS**, 01:29–01:38 | **−19.6 LUFS**, 01:39.2–01:42.8 |
| A · Boat reveal | **−17.3 LUFS**, 03:27–03:35 | **−15.8 LUFS**, 03:35.3–03:41.2 |
| A · Radio | **−19.5 LUFS**, 17:07.5–17:27.45 | **−27.4 LUFS**, 17:29–17:33 |
| B · Door exchange | **−22.9 LUFS**, 02:02.5–02:05.9 | **−21.3 LUFS**, 02:06.85–02:10 |
| B · Window reveal | **−16.4 LUFS**, 08:18.2–08:25.9 | **−20.8 LUFS**, 08:26.8–08:31.2 |
| B · Tunnel exchange and cutaways | **−16.1 LUFS**, 18:42–18:49.65 | **−18.4 LUFS**, 18:50.3–18:57.7 |
| B · Jason's reversal | **−18.6 LUFS**, 22:05.5–22:21.9 | **−19.1 LUFS**, 22:22.2–22:29.4 |

The table compares medians of FFmpeg's momentary readings. Both output-level summaries use the same EBU R128 scan. The positive decoded true peaks are short reconstructed peaks in the released files. Treat these values as readouts, with mix decisions remaining a separate question for each new source. [FFmpeg loudness reference](https://ffmpeg.org/ffmpeg-filters.html#ebur128)

## How IQ7 writes and cuts the jokes

The two recaps use jokes at different sizes. A few are a word or a substituted letter inside a story sentence. Others briefly replace the film picture. B also turns its own opening bumper into a video the family appears to watch. The rows identify the lead-in, where the joke is delivered, and what gets the narration or picture back to the story. Times are positions in A or B as labeled. Spoken timecodes use captioned word starts unless an audio check is specified.

### A · *Apocalypse Z: New World*

| Time | Setup and joke | What the edit does and where it returns |
|---|---|---|
| **00:23.4–00:34** | The premise question converts *zombie* into *sejombi*. The host then lists viewer preparations, ending with the underwear instruction before the show-start cue. | The instructions escalate within the same greeting. The viewer is the subject of the joke. The cue ends the greeting and hands off to the separate bumper. B reuses most of the viewer-preparation sequence before its own bumper. |
| **01:48.96–01:51.92** | The host names the virus **TSJ**, then specifies T in place of R. | A black field builds **T → TS → TSJ**. The full acronym is legible at **01:49.85**. The host says R at **01:51.30**, and the first letter is visibly replaced by **R** at **01:51.35**. The picture displays the spelling the voice has just rejected. At **01:51.92**, the outbreak map takes over as the host says it starts to spread. RSJ is the Indonesian abbreviation for a psychiatric hospital. [Indonesia's Ministry of Health](https://www.kemkes.go.id/id/informasi-kesehatan-jiwa-adalah-hak-semua-orang) |
| **03:00.59–03:02.89** | Introduces Tae and specifies E in place of I. | The lower-screen label reads **Tae** at **03:00.60–03:02.20** and **Tai** by **03:02.60**, shortly after the spoken I at **03:02.29**. The same person remains on screen. The host continues into the assignment at **03:02.89**. It is the acronym joke's letter-substitution mechanism within a normal character introduction. |
| **10:02.90–10:20.70** | The host connects the dangerous mission in Madrid to guarding Mbappé and follows the detour through league standings. | The edit leaves the cabin at **10:03.67**, about **1.1s** before the spoken first name. Crowd footage gives the new subject a face. A flag and stadium widen the reference. The standings graphic makes the ranking readable around the spoken mention of third place. At **10:14.75**, the picture returns to the cabin, roughly **6s** before the next captioned story clause. The visual aside lasts **11.08s**. |
| **12:13.38–12:17.42** | The host calls the Spanish infected more aggressive and compares them to those in *Abadi Nan Jaya* and *Zona Merah*. | Cuts away to an infected close-up outdoors, then a crowd by escalators and an aerial street shot. The comparison uses familiar genre titles as a temporary measuring stick. By **12:17.42** the dark doorway is back on screen. The next action passage progresses through the breach. The precise source of each inserted image was not established. [Netflix on *Abadi Nan Jaya*](https://about.netflix.com/id/news/the-elixir-abadi-nan-jaya), [Vidio on *Zona Merah*](https://www.vidio.com/blog/zona-merah/) |
| **13:47.70–13:53.10** | A real introduction gives Castro's name and rank. The host then appends a pop-Sunda singer biography from Lembang, Bandung. | Castro's label appears near the name and survives a cut to Roberto. Through the fabricated biography, the sampled picture stays on the military sequence. The line's straight introduction and continuing coverage carry the contrast. Film action and subtitled commands follow. The host is back on the team's task by **14:02.1**. |
| **14:55.10–15:02.90** | A slow computer connection prompts a mock quotation attributed in the narration to an official. The question asks what anyone needs fast internet for. | The joke runs over the impatient observers and operator. The final question word starts **14:59.50**. The host begins the next explanation about the internet at **15:00.20**, and the progress window takes over at **15:00.92**. The same subject resumes in under a second of captioned speech. |
| **20:47.8–20:59.6** | Marina's argument for the rescue leads into a joke about a film extra dying quickly and being paid cheaply. | The host introduces filmmaking language over the solemn close-ups of Marina and Roberto. The key noun arrives at **20:51.51**, with the cheap-pay tag around **20:53.70**. The pictures stay in the conversation. A film subtitle is visible around **20:57**, then the host opens the next-day sequence at **20:59.61**. |
| **24:52.51–24:59.01** | An approaching group of infected gets a mock list of admirable traits, including effort, dedication, and persistence. | The running, pushing, and corridor action continue across the list. The description changes the register of the VO while the picture continues to show the threat and maintains the action sequence. |

### B · *The Last House*

| Time | Setup and joke | What the edit does and where it returns |
|---|---|---|
| **01:25.28–01:30.56** | The host calls Cassidy an old puppy, catches the *anak* wording, and corrects himself to an old dog. | The first image identifies Cassidy. The **Cassidy** label persists into a Jason angle. The false start and correction stay in the host track, after which the sentence completes the family introduction. |
| **07:04.56–07:25.52** | A list of ordinary activities moves from games, dance, growing food, and Christmas to the claim that the trapped family downloaded IQ7 videos. | The reference delays the visual payoff. **IQ7** is spoken at **07:06.80**. Remote and disc-player inserts follow, then the family looks toward its television. The cut to a TV showing the opening bumper is at **07:12.75**, about **6s after** the channel name. The screen alternates with shots of the family watching. The bumper's fire effect expands beyond the television at **07:23.0** and crosses into the food shot. The host resumes at **07:24.92** with a one-month time jump and food scarcity. |
| **16:41.08–16:47.44** | Ruth's sea-creature theory prompts the host to name Saitama and Ratu Laut Kidul as possible associations. He then says Jason's concern is keeping his family alive. | The sampled frames remain in Jason and Ruth's interaction through both names. Voice supplies the references while the film faces supply the response. The next clause, around **16:47.44**, narrows the subject back to Jason's responsibility. [VIZ on Saitama](https://www.viz.com/one-punch-man), [UNESCO ICH Courier on Ratu Kidul](https://ichcourier.unesco-ichcap.org/board.es?act=view&b_list=12&bid=A102&list_no=553&mid=a10202000000) |
| **19:05.44–19:08.00** | Finding useful supplies sets up the familiar Indonesian proverb about a welcome discovery. The host substitutes *ulat bulu* for *ulam*. | The changed noun starts at **19:06.56** over the supplies and Ann's reaction. The straight explanation that she found medicine comes back at **19:08.00**. The joke lands inside the reveal, with no separate illustrative sequence in the reviewed frames. [Indonesian language teaching text with the standard proverb](https://repositori.kemendikdasmen.go.id/10738/1/Sahabatku%20Indonesia%20untuk%20Anak%20Sekolah%20Tingkat%20C-1.pdf#page=132) |
| **23:32.36–23:40.04** | After the story ends, the presenter voices a question from the audience about the monsters. Their sudden appearance is compared to a friend arriving to borrow money. | An audience member raises a hand by **23:32.40** and a puzzled person follows. The comparison itself plays over inset creature and film reactions. The recognizable social scenario is in the spoken comparison rather than a literal borrowing scene. |
| **23:40.84–23:47.92** | The host answers with an invented IQ7 Pentagon branch that supposedly researched the question. | A formal meeting scene is visible by **23:41.60**, about **1.2s before** *Pentagon*. A page-turning insert arrives around **23:43.54**, near the research phrase. The presenter pivots back to Ruth's theory around **23:47.9**. The pictures briefly support the fake institutional authority. |
| **24:18.16–24:22.72** | A description of the creatures' water-controlling ability turns into a comparison with game hero Kadita. | Mythic-looking sea figures are shown before and during the name. **Kadita** begins at **24:21.84** over the visible aquatic illustration. By **24:22.70** the picture is back on the film's weathered hoop, and the next sentence returns to the creatures. The pictured illustration is described by appearance. Kadita's identity as the named game character is independently documented. [Mobile Legends' Kadita trailer](https://www.youtube.com/watch?v=z6TbxlPr10w) |
| **24:37.96–24:42.56** | The host asks whether the creatures are cruel, absolves them, blames the viewer, then includes himself. | A dark geometric interstitial precedes the pronouns. A pointing-out figure is visible by **24:40.00**, after *Anda* at **24:39.68**. The graphic changes at about **24:41.33** to a person pointing at himself, around the spoken *saya* at **24:41.64**. Creature footage is back by **24:42.50**, and explanation resumes at **24:42.56**. The visual joke follows the change in who is being blamed. |
| **25:00.20–25:15.96** | A second mock audience question likens the fictional isolation to pandemic restrictions using the terms PPKM and social distancing. | The dark geometric question treatment returns. Film windows and confined people resume over the answer. The host then returns to explaining the fictional objective behind the isolation. |
| **26:35.56–26:41.68** | The familiar goodbye is extended into a crispy-squid and seafood tag, calling back to the sea-creature subject. | The sunset picture gives way to black and the small **Subscribe** card. The final seafood line continues over the card. The tag is in the outgoing audio, with no return to plot coverage. |

### Timing checks and reusable patterns

- **Make the picture contradict one piece of the voice.** A's **TSJ → RSJ** and **Tae → Tai** show the forbidden spelling just as that letter is named. Both preserve the rest of the text and leave the plot immediately afterward. B's two pointing graphics use a related technique with two spoken pronouns. The first image establishes a direction and the next image changes the referent.
- **Separate the reference from its visual payoff.** A's Madrid insert arrives **before** Mbappé's name, illustrates the tangent, and returns to the cabin. B's IQ7 line comes **before** the TV reveal, and the following shot sequence proves the claim by showing the family and the screen. A opens the new visual subject early. B lets the audience hear the claim, then builds to evidence for it.
- **B actually reuses the bumper audio during the TV joke.** I compared one-second mono waveform windows after band-pass filtering. All 13 successive windows from **07:10–07:23** matched **00:35.84–00:48.84** in B's opening at the same **394.159s offset**, with normalized correlations **0.950–0.995**. The match extends over shots of the family and the television. The picture, sound, and move into the next story block all participate in the joke.
- **Keep coverage when the joke is carried by a word.** The Castro biography, the actor-payment remark, and the proverb substitution use ongoing story footage. Their punchlines are spoken changes in what a sentence means. The voice moves back to the fictional facts or hands over to a film event without requiring a separate comic visual.
- **Give direct-address jokes a separate visual context.** B's viewer question, mock research team, Kadita comparison, and self-accusation are after **TAMAT**. They share the framed commentary treatment, with short illustrative substitutions inside it. In A's body, the football tangent must return to the story location. In B's afterword, a joke can return to the next claim in the explanation.

To log a comparable joke, record `story or explanation cue | expected continuation | changed word or referent | first payoff frame | audio continuation or break | return frame | next factual clause`. When the only change is a spoken phrase, the useful picture entries are the ongoing coverage and the next story cut. When the joke depends on a graphic or cutaway, the useful measurements are the first readable payoff and its offset from the spoken trigger.

## Cue sheet for another film

The sequence rows describe operations seen in one or both references. Choose a row when the new material has the corresponding kind of evidence. Keep its timing relative to the real line or picture event. The sample durations describe the references and provide a scale for inspection.

| Beat type | Picture events to mark | Use of host and film audio | Checks before locking |
|---|---|---|---|
| **Compressed exposition** | First informative frame, first visible proof, and at least one reaction or location view | Keep the host's explanation continuous across the necessary picture changes. | Each shot contributes geography, a new fact, or a reaction already attributed to a character. A new sentence starts on a new situation when one occurs. |
| **Object or name cue** | First frame where the object is legible, spoken identification, last readable frame, label out | Align the name with the face or insert. Let a separate overlay cross a subsequent shot when the spoken introduction continues. | Confirm the subject is identifiable on entry. Track label positions and avoid an unwanted overlap if the next caption or name needs the same space. |
| **Dialogue within a host paragraph** | Speaker's first frame, listener cut, subtitle in/out, and host return | Summarize context in VO, leave an interval for the source turn, then resume with the decision or result. | Check the released sound itself. Captions or lip movement alone leave uncertainty about which voice is foregrounded. A held subtitle can cover a listener cut. |
| **Surprise or action** | Cue phrase end, first readable reveal, first action/reaction, host return | End the setup on the open question, then allow the event to occupy the speech gap. | Review lead-in and outcome separately. A reveals the attack around 4s after the phrase ends. B reveals the visitor around 2s after its phrase ends. |
| **Intent and delayed action** | Spoken decision, first decision reaction, physical completion, and next scene cue | Give the decision in VO while the film plays the response. Leave room at the end for the movement or result. | Record the actual lag. A puts the descent about 15s after the named choice. B allows the picture to establish the release before the host describes it. |
| **Time jump or slow state change** | Last before image, cue/card arrival, first after view, and a changed person or prop | Let the host state the elapsed time, then explain the new condition over visible differences. | Keep the strongest before/after anchor identifiable. A uses a new role and location. B uses a card and change within the same location. |
| **A joke inside a story beat** | Original subject, changed letter/object or inserted shot if present, and return to film coverage | Use the ongoing explanation as the setup. Deliver the change in the host's line, the cut, or the two together. | Mark the spoken trigger and first visible payoff separately. A's letter changes nearly coincide with the spoken alternative. B's TV reveal follows the channel name by about 6s. |
| **Post-story explanation** | Final plot frame, end card, address to the audience, start of explanatory pictures, and sign-off | Start a new speech block after the plot ends. Its subject can be the closing observation, a question, or an explanation. | Tag which facts come from plot footage and which come from the host's commentary. A and B use different durations here while sharing the closing-image treatment. |

Minimal row format for a new edit log

`Beat | VO summary in/out | word cue | picture in/cut/out | visible evidence time | source speech/event in/out | subtitle in/out | VO return | next beat`

For a timing pass, compare the **voice-to-picture offset**, the **number of picture changes inside a single spoken thought**, and the **sound or action occupying any speech gap**. These are the relationships repeated across the reference edits. Fixed shot length, a fixed pause length, and one fixed ratio of recap to commentary would discard the variation the measurements show.

## Reference A evidence · *Apocalypse Z: New World*

Times with decimals come from cut candidates checked against frames or from caption/ASR cues. A phrase written under a picture means it occurs in the same part of the edit. Specific leads and lags are called out where both sides could be timed.

### 1. Beach call, 01:29–01:47.5

| Recap time | Picture order | Narration or source audio evidence |
|---|---|---|
| 01:29–01:32.3 | Enlarged, legible notification accusing the father, then Roberto's reaction on the beach. | The host moves from the accusations to the father calling. |
| 01:32.3–01:36.5 | Phone in hand, then a rear angle as Roberto brings it to his ear. | Host summarizes the instruction to leave. *Bandara* begins at **01:36.1**. |
| 01:36.5–01:39.2 | Front/side phone close-up. | VO gives the airspace deadline. The final caption word starts **01:38.6**. |
| 01:39.2–01:41.1 | Cut to the rear of Roberto's head. An Indonesian subtitle carries the father's instruction. | A short local decode identifies Spanish telling Roberto to go to the airport immediately. It is a direct speech insert after the host's paraphrase. |
| 01:41.1–01:43.4 | Cut back to Roberto's face, with a new Indonesian subtitle for his reply. | The edit keeps Roberto's acknowledgment in the film exchange before it leaves the scene. |
| 01:43.4–01:45.6 | Aerial beach wide. | Between the call exchange and the next host clause. |
| 01:45.6–01:47.5 | Cut into microscope-style imagery. Then a different textured organism image. | New host clause starts **01:45.6**. The word *virus* is around **01:47.5**. The subject category is on screen about **2s** before he names it. |

This example contains three distinct synchronization points. The phone operates as coverage for paraphrase, the close-ups carry two source-dialogue turns, and the first outbreak image begins with the new narration block. The host's and the father's airport instructions occupy adjacent audio slots. The editor uses both versions of that story fact in this case.

### 2. Boat photo and attack, 03:25–03:50

| Recap time | Picture order | Narration or source audio evidence |
|---|---|---|
| 03:25–03:27 | Roberto looks down. His hand reaches toward the cabinet. | Host says Roberto is checking the space on his own and starts the discovery clause. |
| 03:27.8–03:29.1 | Photo lifts into the frame and resolves into three identifiable people. | *Foto* starts **03:28.59**. At **03:28.55–03:28.80** all three are clearly visible. The picture is placed at the named clue. |
| 03:29–03:35.8 | Hand holding photo, then cabinet detail, then Roberto looking off-frame. | Host identifies the couple and son, moves to suspicion, and ends with a sudden-event connector. The local decode places the phrase end near **03:35.8**. |
| 03:36.2–03:39.9 | Cabin wider angle, dark doorway and circular view, then Roberto framed against the opening. A figure appears in the doorway. | Host is between clauses. The sequence still changes angle and advances. |
| About 03:40–03:42.2 | Close attack reveal, cut back to the cabin, and rapid changes around Roberto and the attacker. | Auto captions mark a scream around **03:40.7**. Local decode places the returning host at **03:42.2**. |
| 03:42.2–03:50 | The struggle carries on over several angles. | Host names the infected man and explains the relationship to the photo. The first action image lands roughly **2.2s before** the host returns. |

The observed sequence is **named object → actor reaction → timed voice break → event → returning explanation**. The voice break from the setup phrase to the next host phrase is **about 6.5s**. Within it, approximately 4s elapse before the close reveal. The edit retains visible suspense before the event as well as the start of the action afterward.

### 3. Airborne Madrid aside, 09:57–10:22

| Recap time | Picture | Spoken alignment |
|---|---|---|
| 09:57–10:03.67 | Roberto, group coverage, Marina close-up in the aircraft. | The host continues Marina's warning and mentions Madrid around **10:02.9**. |
| 10:03.67–10:08.08 | Outside-the-film crowd footage. The referenced footballer is visible well before the cut away. | *Kylian* starts **10:04.8**, *Mbappé* **10:05.2**. The edit leaves the film about **1.1s before** the first name is spoken. The same narration passage continues. |
| 10:08.08–10:09.67 | Spanish flag over city footage. | The host continues the football aside. |
| 10:09.67–10:11.33 | Stadium interior. The table becomes visible over the stadium by about **10:10.6**. | Third place and the standings are spoken around **10:10.5–10:10.9**. |
| 10:11.33–10:14.75 | City wide under the same centered standings graphic. The ranking is readable at **10:11.46**. | Host continues to speak about league position and finishes the aside with Spain around **10:14.1**. |
| 10:14.75 onward | Hard cut back to Roberto in the aircraft, then Marina and the team. | The picture returns roughly **6s before** the captioned host transition back into arrival narration, **10:20.7**. |

The insert occupies **11.08s** from its first picture to its return cut. There are four background states within it. The standings graphic crosses the stadium-to-city background change and exits with the insert. Cutting back to the same location ahead of the next host clause is observable here. The fast camera movement in the crowd footage is one reason the visual-change score requires inspection before interpreting it as a cut count.

### 4. Airport breach, 11:14–11:39

| Recap time | Picture | Spoken alignment |
|---|---|---|
| 11:14–11:18.8 | Major in close-up, then roof and sky with a small drone visible. | Host first states the major's confidence, then changes direction with *tetapi*. *Drone* is around **11:18.1**, while the sky shot is on screen. |
| 11:18.8–11:23 | Operator with headset, point-of-view movement at the wall, overhead view of numbers on the ground. | Host describes the larger group. The aerial crowd is visible by **11:21.6**, as that description is still in progress. |
| 11:23–11:25.5 | Back to the major and ground-level group coverage. | The host ends the setup with a short forward-pointing clause. The local decode places its end near **11:25.5**. |
| 11:25.7–11:31.5 | Rapid changes among advancing figures, wide view, defenders, and a close ground-level moment. | There is a break between the long host clauses. The main action begins in the break. |
| 11:31.54–11:34.54 | Cut to high-angle view of the fence, then at **11:33.08** to the operator's face with an Indonesian subtitle about the breach. | The source-audio interval contains a short speech turn. The video text identifies the breach on the operator shot. |
| 11:34.54–11:39 | Major's reaction, wider view of the retreat, others moving from position. | The next sustained host clause begins around **11:34.6** and specifies the breach and the retreat. |

Here the coverage generalizes to **observer → observation device → what it sees → observer's reaction**. During the action gap the cut rhythm increases and the edit returns to a named point of geography (the fence) before the host explains what has changed. The gap between sustained host clauses is about **9s**. It includes a short film-speech cue.

### 5. Computer connection and bot reveal, 14:55–15:30

| Recap time | Picture | Spoken alignment |
|---|---|---|
| 14:55–15:01 | Operator's face, observers, operator again, then a connection progress window. | Host says the connection is slow and adds a brief aside. The people are visible first. The screen demonstrates the technical step. |
| 15:01–15:09.4 | Connection window, Roberto, Marina, command window, group at the desk. | One host clause describes the telephone connection and people searching for news across at least five picture changes. |
| 15:09.4–15:14.1 | Terminal, reaction, channel list, chat room. | The captioned word at **15:09.7** is followed by a gap in host coverage. The picture continues from setup into an identifiable chat. |
| 15:14.13–15:16.13 | Cut to the operator smiling and speaking. The bottom subtitle is visible from at least **15:14.8 to 15:16.0**. | This is a visibly subtitled film-speech window. The short local decode is unreliable here, so the displayed subtitle and the picture establish the window. |
| 15:16.13–15:21.04 | Roberto and Marina reacting, chat text, and another operator reaction. | Host restarts at **15:16.2** with the message arriving and the possibility of someone answering. |
| 15:21.04–15:24.7 | Full terminal image: Madrid activity, greeting, then the reply changes in place. At **15:21.2** it has an ellipsis. At **15:21.7** the bot reply is legible. It remains in frame through **15:24.7**. | Host starts the reversal at **15:21.0**, reaches *pesan otomatis* at **15:23.1–15:23.4**, and says *bot* at **15:24.5**. The explicit picture answer arrives between **2.8s and 3.3s before** that final word and remains visible when it is spoken. |
| After 15:24.7 | The chat sequence proceeds to the last activity and Marina's email request. | The host adds consequences beyond the visible answer. |

This differs from cutting to an illustration on the final noun. The terminal content updates while the image is held, so changing words within the shot do part of the work. The preceding reaction shots establish who expects an answer before the result is shown.

### 6. Family conversation and lantern, 16:23–17:08

- At **16:23–16:35**, one summary of Roberto's family and the accusations against his father plays across Marina's close-up, a wider two-person composition, and alternating close-ups. The picture remains inside the conversation while the host compresses its content.
- Around **16:35.1–16:39.0**, two Spanish turns are recoverable from the local audio decode. Marina expresses sympathy, then Roberto responds. The visible Indonesian subtitles appear on the respective faces, sampled at **16:36** and **16:38**. The host resumes around **16:39.8** and summarizes what Marina says next.
- The returning host paragraph carries Marina's account of her sister through alternating close-ups. The final caption word starts **16:57.5**. A short film line about still having time to say goodbye plays around **16:59–17:00**. Hold the distinction between the audio line and the subtitle, which is visible on Roberto's close-up through the sampled **17:00** frame.
- Then the picture changes in order to **a handwritten name at 17:01.2**, **the two faces and a flame around 17:02.8**, **the lit lantern at 17:04.8**, and **lights in the distance at 17:06**. The next captioned host clause starts at **17:07.5**. At **17:07.35** the frame is near-black. By **17:07.60**, the new radio close-up is visible. The move from private grief to the communications room happens across that dark transition.

There is roughly **10s** between the last recognized host word of the family passage and the first recognized host word in the next room. It accommodates a retained source line, several distinct memory or ritual images, and the transition. The scene gives those images their own stretch of time even though the recurring narration before and after is dense.

### 7. Radio exchange, 17:07.5–18:00

| Recap time | Picture order | Host or film counterpart |
|---|---|---|
| 17:07.5–17:15 | Fade into handheld radio in close-up. Cut to the group, Roberto, another listener, and back to group coverage. | Host introduces communication and says who is still alive. The radio appears within the sampled interval containing the location cue. |
| 17:15–17:27.7 | Return to radio, a wider view through glass, individual listeners, operator/group, another radio close-up, and faces. | The host describes defenses and the caller's situation. The same exposition proceeds over changing angles in one room. The caller remains represented by the device and listening faces in these reviewed shots. |
| 17:29.1–17:32.5 | Listener, cut through foreground figures, Castro, then Roberto. The same bottom subtitle is visible at **17:29.5**, **17:31**, and **17:32**. | Brief Spanish source window. A local decode captures the caller describing defenses about to fall. The displayed line conveys that they cannot hold another day. |
| Around 17:33–17:34.2 | Roberto is held with Alicia's name in the source subtitle. | Source exchange continues immediately before the host resumes. |
| 17:34.2–17:54.5 | At **17:34.26** an outstretched hand and radio are visible. At **17:35.7** Castro is on the radio. Close-ups of other listeners alternate with hers. | Host names the captain and describes the handover, request to hold on, and why the caller distrusts that promise. The picture shows the handoff within about a second of the host phrase. |
| 17:55.3–17:58.5 | Castro's close-up, then at **17:56.83** a cut toward the operator with Castro at the edge. The Indonesian question remains visible on both sides of that cut, followed by Alicia's name alone. | The short Spanish decode verifies Castro asking whether Alicia can hear and then repeating her name. |
| Around 18:00 | Cut from the radio grouping back to individual reactions. | Host returns to Marina's decision about the rescue. The room continues under the new narration paragraph. |

This section repeats **host summary → source reply → host summary → source follow-up**. The same subtitle is visible on both sides of the **17:56.83** picture cut. The exact source-audio trim at that cut remains uncertain.

### 8. Roberto's decision and the delayed visible action, 22:24–23:02

| Recap time | Picture order | Spoken alignment |
|---|---|---|
| 22:24–22:33 | Roberto seated, crew preparing to descend, rope and aircraft details, roof and stadium geography. | The earlier host clause describes the risk. The picture establishes the position of the aircraft and the other characters before the protagonist moves. |
| 22:33.1–22:36.17 | Marina by the door, subtitled departure cue, Roberto in the headset, then the crew continues moving out. | A short Spanish utterance is present around **22:33.2–22:34.5**. The host starts the next block at **22:36.2**. |
| 22:36.17–22:42 | Crew, stadium wide, people below, then Roberto in the cabin and the pilot. | Host says Marina and the crew descend. He names Roberto at **22:39.4** and his decision at **22:41.5–22:42.2**. |
| 22:42–22:54.8 | Alternates Escalona, Prit, Roberto, then Tae, with the rest of the immediate cabin action. | VO explains the reactions and Roberto's reason. Local decode ends the phrase around **22:54.8**. The spoken decision precedes the shot proving the descent. |
| 22:54.96–22:57.08 | Roberto at the opening, then an exterior with the helicopter and the stadium. | Space after the host sentence. The characters' relationship to the location is re-established before the action shot. |
| 22:57.08–23:02.2 | First sampled angle clearly showing Roberto on the rope at **22:57.21**. Then teammates and Marina looking up or reacting, Roberto in the new space, and another reaction. | The descent is visible roughly **15s after** the stated decision and **2.3s after** the host phrase ends. The next host block begins around **23:02.2**. |

The edit states intent, cuts through reactions while the characters are still in the aircraft, shows geography, and finally shows the action. This places the spoken decision about 15s ahead of visible completion. The repeatable order is decision, reactions, re-established geography, and physical action.

### Graphics and source-text placement

| Graphic or text | Visible timing and behavior | Audio relationship |
|---|---|---|
| **Tae / Tai** | No label at **03:00.20**. **Tae** is visible at **03:00.60–03:02.20**. By **03:02.60**, the picture label reads **Tai** on the same character. White text near lower center. | The captioned spoken name begins **03:00.59**. The visible spelling changes during a spoken spelling joke. The text is part of the timing of the joke. |
| **Prit** | Present by **04:33.30** on Prit. Stays in fixed lower screen position through the next angle and is still visible over Roberto at **04:36.70**. Gone at **04:37.30**. | Name begins **04:33.29**. The graphic starts with the introduction and carries through neighboring coverage. |
| **Marina** | Absent at **06:57.40**. Present on her by **06:57.70**, remains in the same lower-left position over Roberto through **07:01.00**, and is gone on the wider shot by **07:01.40**. | Name begins **06:57.50**. The label continues during the description of her former role. |
| **Castro** | Absent at **13:47.50**, present by **13:47.80**. Survives the cut to Roberto around **13:49.50**. Visible at **13:50.50**, absent at **13:51.20**. | Name begins **13:47.70**. The name graphic is synchronized with the introduction. Its hold continues into the next spoken clause. |
| **Film dialogue subtitles** | Smaller text close to the bottom of frame. In the radio exchange the text remains through reaction cuts. At the beach the subtitle changes with the father's and Roberto's turns. | A dialogue subtitle follows the selected film exchange. Name graphics continue through neighboring shots by a separate timing pattern. |
| **Phone and terminal** | The phone and terminal occupy enough of the frame for individual lines to be read. The terminal reply changes within a held shot. | The host can summarize the meaning before, during, or after the readable detail, as the phone and bot scenes show. |
| **Standings graphic** | Fades in over a stadium view and remains over the next background, a city wide. The whole insert cuts away at **10:14.75**. | Begins around the third-place/standings phrase and stays until the aside is over. |

The repeated onboarding pattern in the sampled names is **show the character, bring in the label at the spoken name to within a few tenths of a second, then retain the graphic for the remainder of the introduction even when the picture cuts**. Position varies across names. The labels stay in screen space as the image changes and are observable as picture overlays in the finished master.

## Reference B evidence · *The Last House*

### Named shots and labels, 01:05–01:27

| Captioned name start | Picture anchor | Graphic behavior in sampled frames |
|---|---|---|
| **Jason 01:05.84** | Driver's face by **01:05.80**, after rear coverage in the car | Graphic is visible by **01:05.91** and remains across the cut to the grille and plate, still visible at **01:08.40**. |
| **Ann 01:20.00** | Ann on the bed by **01:19.60** | Absent at **01:19.90**, visible at **01:20.20–01:21.25**, then the next person's coverage. |
| **Graham 01:21.20** | Cut to Graham looking up around **01:21.33** | Visible by **01:21.45**, and still visible at **01:22.80**. |
| **Ruth 01:23.08** | Her close-up around **01:23.04** | Visible by **01:23.15**. Carries through a hands/prop shot and briefly over Cassidy's first face angle, still reading Ruth at **01:25.10**. |
| **Cassidy 01:25.28** | Dog's face already visible before the name | The graphic now reads Cassidy by **01:25.40**. It continues across the next cut, visible over Jason at **01:26.60**. |

The edits place the name entry around the spoken syllable or the first clear angle, then give the text a hold independent of that first angle. The held Ruth label briefly overlaps the next subject's image. By comparison, A's Prit and Marina labels extend onto reactions from someone in the same conversation.

### Door and window, 02:02–02:46

| Recap time | Picture | Speech and event alignment |
|---|---|---|
| **02:02.71–02:05.5** | Insert of a hand on the lock, then Ruth and Graham at the door. | The host describes the children finding the front door sealed. Captioned *pintu* starts **02:04.20**. The object is shown before he names the problem. |
| **02:06.54–02:11.25** | Jason, a tighter grip on the knob, Jason again, then the family together in a wider frame. An Indonesian subtitle spans the knob detail and Jason's face at **02:07.58** and **02:09.37**. | Host pauses mid-thought after a conjunction. The short local decode identifies English in this interval. The paired subtitles convey blame and a response. Captioned VO continues at **02:11.24**. |
| **02:11.25–02:19.7** | Jason near another exit, Graham and Ruth trying windows, then Jason studies the front door again. | The resumed sentence states that all the exits are sealed and sets up Jason's attempt. It keeps running through the changes in angle. |
| **02:20.58–02:25.04** | Jason approaches, contact on the door, loss of balance, floor reaction. A child calling to him and his response appear as bottom subtitles at **02:23.37** and **02:24.54**. | The event is given a second gap after the connector at **02:19.68**. English is audible in that window, with the on-screen text supplying the exchange. Host resumes by **02:25.04** with the failed result. |
| **02:25.04–02:39.96** | Turns toward the window. Wide of the attempt, cracked-glass insert at about **02:30.5**, then faces reacting to the glass. | Host summarizes the failed attempt and begins explaining the water boundary around **02:35.2**. The cracked window is already established as the focus before the explanation. |
| **02:40–02:46** | Reaction and another glass close-up at **02:44–02:45**, then a view through or across the glass as the next situation arrives. | There is a brief gap after the explanation. The host returns to introduce the neighbor. |

The source exchange is preserved twice while the same sealed-house problem is still unfolding. The first slot interrupts the sentence on a conjunction. The second isolates the impact and family reaction. Between the slots, the VO connects several attempts covered in different parts of the room.

### Visitor through rain and glass, 08:18–08:45

| Recap time | Picture | Speech and event alignment |
|---|---|---|
| **08:18–08:25.6** | Rain outside, Ruth's silhouette walking inside, then toys and Ruth on the floor. | Host establishes time, weather, and who is alone. Captioned sudden-event cue starts **08:25.64**. The local audio decode places the phrase end around **08:26.74**. |
| **08:25.9–08:28.8** | Dog insert, repeated angles from behind Ruth as she approaches the curtain, curtain opening. The visitor is clearly visible through rain in the **08:28.83** sample. | The first readable visitor image arrives about **2.1s** after the decoded phrase ends, during the host's pause. |
| **08:29–08:31.2** | Visitor at the glass, cut inside to Ruth and then Jason. Flashes alter brightness within the window and reaction coverage. | Local decode puts the host re-entry at about **08:31.12**. The VO break is **about 4.4s**. |
| **08:31.2–08:39.9** | Alternation between adults inside and the visitor outside, framed mostly through the same barrier. | The host identifies the woman and condenses her warning and request into Indonesian narration. |
| **08:39.9–08:45** | Ann's hand and face at the glass, reverse to the visitor outside, then back toward the family. | The explanation shifts from the visitor's request to the threat behind her. The turn can be located by the host's new clause and the reactions independently of any single flash. |

The structure matches A's boat attack at the sentence level. A continuous setup stops, a visible subject arrives, and the next spoken clause names or explains what has appeared. B's event comes sooner relative to its phrase end. The sudden light changes supply extra detector hits, and the before/after frames distinguish those hits from changes of angle.

### Elapsed time and recurring props, 05:49–06:10 and 13:48–14:07

- **One-week cue.** The VO starts *Satu minggu* at **05:49.32**. The neighboring house cuts to tomato preparation around **05:49.92**, and the thin handwritten **1 WEEK** finishes building by the sample at **05:52.29**. At **05:53.9–05:54.7** the host names the tomato preparation over kitchen angles. A tighter utensil/hand image is visible by **05:59.25**, and the VO identifies tomato seeds at **06:01.40–06:01.72**. The explanation of why Ann saves them plays on the adults' reactions. A bottom dialogue subtitle returns around **06:09.41**. The wider recap later uses the plants and food as visible consequences of a decision seeded earlier.
- **Five-year cue.** The end of the earlier passage covers the family, an outside device, and a weathered basketball hoop. At **13:53.00** the sample is black. At **13:53.50–13:54.00**, **5 YEARS LATER** is fully readable. The caption starts *5 tahun* around **13:53.00**. By **13:54.50**, picture returns to overgrown outdoor details. By **13:56.50**, Jason's and Ann's appearance establishes a changed condition, followed by older Graham around **13:58.00**. The host's description of the equipment and growing area runs under distinct inserts and the plant-filled interior through **14:07**. The recap preserves the feature's change in the house and cast appearances as elapsed-time evidence. [Netflix's account of the feature's time jump](https://www.netflix.com/tudum/articles/the-last-house-ending-explained)

Both jumps use a spoken time announcement and a visual one. Their picture treatments differ. The first writes onto an in-scene close-up. The second gives the jump a separate black card, then proves it with a changed environment and changed people.

### Tunnel, monitor, and off-screen dialogue, 18:42–19:08

| Recap time | Picture | Speech and event alignment |
|---|---|---|
| **18:42–18:49.5** | Ann inside a narrow dark space, with the handheld light and different views of the opening. | Host describes the intended move and where the boundary goes. The last captioned word starts **18:49.44**. |
| **18:50.29–18:52.42** | Cut to a small monitor with visible noise, then Jason holding the device. The same two-line dialogue subtitle is visible on the monitor angle at **18:50.41** and on Jason at **18:51.49**. | Local English decode recovers the reply asking her to come back. The on-screen translation also conveys Ann's intent to try the opening. |
| **18:52.42–18:57.84** | Back to the monitor, the family react, the neighboring house seen across the rain, then a light moving through the new space. | The Indonesian host has yet to return to summarize arrival. The edit communicates distance, uncertainty, and the result visually. |
| **18:57.84–19:07** | Ann's light inside the next room, a detail of teeth, her search from room to room, and bottles in the foreground by **19:06.12**. | Host resumes at **18:57.84**, names the dentist around **19:00.08**, and describes the search. The teeth enter the picture around **18:59.58**, about half a second before the profession is named. The bottles are visible under the spoken discovery passage. |

The monitor, reply, and reactions let the audience follow the person away from the room without a continuous host explanation. This is the nearest B counterpart to A's radio exchange. B then supplies a second legible object as a location cue for the person who moved away. The gap is about **8s** from the end of the last captioned word to the new clause, with the exact phrase end uncertain by part of a second.

### Reversal and exit, 22:05–22:43

- Beginning around **22:05**, host narration tells us that Ruth asks Jason to show compassion. The voice continues through faces and objects in the present. The spoken move into Jason remembering earlier moments falls around **22:14**. Near **22:17.6–22:20.1**, several warmer domestic shots cut into the blue flooded coverage, then the picture returns to the current moment at **22:20.45**. This is an observed visual switch in scene state under the memory clause. The available recap shows the order and the contrast in lighting, with exact source-film shot provenance unconfirmed.
- At approximately **22:22.18**, the local decode puts the end of the host's phrase. The next pictures include Jason and the creature, the implement in his hand, Jason's movement away, and reactions. The relevant changes are visible through **22:24–22:29**. A fresh host clause is aligned near **22:28.96** by the local decode and **22:29.68** by captions. The estimates give a pause of **roughly 7s**. The new sentence explains the result after pictures have already shown the change of behavior.
- At **22:37.62**, the family is beside the bright doorway, then the creature appears again. At **22:39.95**, a threshold angle is visible, and by **22:41.20** the group is shown outside. The host starts the passage about their freedom near **22:40.16**. The completed exterior image and the spoken transition fall close together. The sequence uses a delayed explanation for the reversal and much closer picture/word alignment for the exit.

### Where the plot stops and the addressing of viewers begins, 23:14–26:42

| Recap time | Picture | Role of the host |
|---|---|---|
| **23:14.96–23:24.88** | Last stretch of film: water, individual family shots, an overhead boat image with **DAY 1**, then black. | The last plot-clause word starts about **23:14.96**. The pictures continue for several seconds. The next captioned host word is *Tamat* at **23:24.88**. |
| **23:25–23:32.4** | Centered **TAMAT** on black. At **23:27.71** the picture cuts to a sailboat inside a rounded inset with a dark surround. | A short end reaction, then a change of address. At **23:32.36** the host poses a viewer question. |
| **23:32.4–about 26:00.5** | An inset montage alternates film images with illustrative cutaways. Examples include a raised hand, a confused man, book pages, ocean footage, and later environmental imagery. The rounded treatment remains through most of that block. | The host answers the question, then presents an explanation of origins, motives, and the story's outcome in direct address. This is the host's commentary section. The film's final action has already been shown. |
| **About 26:01–26:36** | Transition from a creature image to the sunset/car silhouette used in A; held through the closing message and sign-off. | The move into the closing observation starts at **26:00.84**. The host thanks viewers and signs off over this visual. |
| **About 26:37–26:42.661** | Black, then small centered **Subscribe**, visible by **26:39** and still visible near the final frame. | Extra short host tags continue under part of the end card. |

B separates a **2m33s illustrated commentary block** from the final closing visual. Its opening also used a rounded preview frame, so that treatment reappears after the unframed plot coverage. A proceeds from its film ending into a much shorter closing observation with minimal new coverage. The shared silhouette and subscribe treatment are observable across the two masters. The size of the commentary section and the way it is covered differ.

## Evidence, boundaries, and links

- **Reference A** [local master](</Users/farid/Projects/Youtube/prf_movie/Reference/IQ7/FILM ZOMBIE TERBARU 2026 ‼️ [N-DArSZye8I].mkv>) and [original upload with audio and captions](https://youtu.be/N-DArSZye8I).
- **Reference B** [local master](</Users/farid/Projects/Youtube/prf_movie/Reference/IQ7/SEMUA ORANG TIBA-TIBA TERJEBAK DI DALAM RUMAH ‼️ [jS0wqCM3j2Y].mkv>) and [original upload with audio and captions](https://youtu.be/jS0wqCM3j2Y).
- **Picture and audio timing.** Both videos were sampled across their full duration and inspected more densely at the timecoded examples. Cut candidates were checked against frames. Host timing comes from the original Indonesian automatic VTT. Short local decodes cross-check selected English, Spanish, and Indonesian cues where there is a reliable match. Bottom subtitles were checked against the visible images. A difference between caption and decoded time is reported as an estimate or range. Original track levels, clip handles, and exact source-film ordering require the original tracks, timelines, or complete feature comparison.
- **A beat boundaries.** 00:55, 01:45, 02:38, 03:39, 04:24, 05:48, 06:51, 07:19, 08:33, 09:19, 10:16, 10:58, 11:44, 13:38, 14:02, 14:49, 15:41, 17:07, 18:33, 20:20, 21:00, 22:38, 23:02, 25:06, 25:55, 26:17, and the end marker at 26:38.
- **B beat boundaries.** 00:55, 01:15, 01:56, 02:44, 03:25, 04:00, 04:40, 05:12, 05:49, 06:37, 07:25, 08:18, 09:10, 09:51, 11:15, 12:00, 13:13, 13:53, 15:10, 15:59, 17:00, 17:38, 18:33, 19:20, 19:54, 20:20, 21:35, 22:05, 22:40, 23:06, and the end marker at 23:25.
