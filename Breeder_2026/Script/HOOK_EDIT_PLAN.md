# Latest edit — two-second pause after hook

Owner requested a two-second gap after the final hook and fades around the gap. Hook remains 480 frames / 20.020 s, followed by 48 frames / 2.002 s of black and silence. Opening picture and narrator now start at frame 528 / 22.022 s. Total Opening sequence is 1502 frames / 62.645917 s.

Removed the old hook-to-Opening cross-dissolve and replaced it with separate one-sided fades: hook last picture clip to black over 12 frames, Opening first picture clip from black over 12 frames (~0.5005 s each). Source-film audio fades out over the final 12 hook frames. Narration audio is not faded, to preserve word starts. All original clip source-ins/durations unchanged; only the original Opening group moved by 48 frames. Hook clips and captions unchanged. Original final picture fade remains.

Verified exact saved timeline positions and transition endpoints. Native frame at 21 s is all black, and the frame at 22.3 s contains the emerging Opening picture. Preview: %TEMP%/breeder-hook-pause-opening-review.mp4. Earlier review files omit the pause and are obsolete.

# Hook — 5 scenes before Opening

Owner requested five four-second scenes before narration. At source rate 24000/1001 fps, each clip is 96 frames (4.004 s), total 480 frames (20.020 s). Opening narration and all existing Opening picture/graphics were moved together by exactly 480 frames without source trims or overwritten clips. Full Opening sequence is now 1454 frames (60.644 s).

| Local range | Scene | Source start | Source duration |
|---|---|---:|---:|
| 0.000–4.004 s | Patti gun threat | 4689.643 s | 4.004 s |
| 4.004–8.008 s | Russell trapped with fridge specimens | 4100.013 s | 4.004 s |
| 8.008–12.012 s | Patti injection and protests | 4929.758 s | 4.004 s |
| 12.012–16.016 s | Closing door and confinement | 4949.987 s | 4.004 s |
| 16.016–20.020 s | Freezer distress | 4999.995 s | 4.004 s |

Each shot uses picture and original movie sound from identical source-in samples/ticks. Source 5.1 sound is mixed into sequence stereo by FilmCraft. Narrator is absent throughout the hook. Indonesian native captions added only for the two spoken source windows, translated from source subtitles; no added voice or external music. Film audio gains measured per shot for intelligibility and balanced handoff. Last shot picture fades 8 frames, source audio fades 6 frames; existing Opening fade-in retained after hook.

Export previews must set burnCaptions:true explicitly, otherwise FilmCraft defaults to no burned captions.

Technical checks:
```json
{
  "hook_frames": 480,
  "hook_seconds": 20.02,
  "shot_frames": 96,
  "shot_seconds": 4.004,
  "shots": 5,
  "full_sequence_frames": 1454,
  "full_sequence_seconds": 60.64391666666667,
  "peak_dbfs": -6.009719371795654,
  "hook_lufs_by_shot": [
    -20.406605228845446,
    -28.005483477785106,
    -20.401613503606324,
    -24.002459656223053,
    -22.404232436001234
  ],
  "opening_vo_shift_samples": 960960,
  "opening_vo_correlation": 0.9999022483825684,
  "finite": true,
  "clipped": false
}
```

Measured gains:
```json
[
  {
    "shot": 1,
    "old_lufs": -35.30543933995368,
    "old_peak": -21.566516876220703,
    "new_clip_gain_db": 8.90543933995368,
    "target": -20.4
  },
  {
    "shot": 2,
    "old_lufs": -40.79737327241578,
    "old_peak": -29.540613174438477,
    "new_clip_gain_db": 6.797373272415783,
    "target": -28
  },
  {
    "shot": 3,
    "old_lufs": -27.489696927837947,
    "old_peak": -17.02660369873047,
    "new_clip_gain_db": 1.0896969278379487,
    "target": -20.4
  },
  {
    "shot": 4,
    "old_lufs": -30.837802144523295,
    "old_peak": -17.499622344970703,
    "new_clip_gain_db": 0.8378021445232946,
    "target": -24
  },
  {
    "shot": 5,
    "old_lufs": -30.4006596793823,
    "old_peak": -19.469486236572266,
    "new_clip_gain_db": 2.000659679382302,
    "target": -22.4
  }
]
```

Source/sample frames and native caption frame inspected visually. Technical audio and sync verification performed. Normal-speed listening review remains pending. Scene selections are editorial choices rather than a claim that these are objectively the five best moments.
