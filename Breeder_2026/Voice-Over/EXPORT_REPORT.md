# Approved VO exports

Owner requested reverting the heavy pitch to the original voice. All pitch-shift inserts removed; the six original cleanup/stabilization inserts and original trim values restored. Every clip and timing value remained unchanged. These exports replace the earlier heavier-voice masters; previous exports are archived in the task-specific temporary directory.

10 WAV masters: 48 kHz, 32-bit float mono. Each native bounce starts at zero and ends at the final clip sample, normalize and dither disabled. Both native stereo channels were verified bit-identical; one channel was retained sample-for-sample. Non-audio RIFF chunks preserved, with mono format/channel-mask metadata updated. All samples finite and no clipping. Staged and published file hashes match.

| File | Seconds | Frames | Peak dBFS | Mono LUFS |
|---|---:|---:|---:|---:|
| VO OPENING.wav | 40.610 | 1949279 | -6.00 | -23.29 |
| VO PART 1.wav | 57.078 | 2739758 | -6.00 | -23.40 |
| VO PART 2.wav | 166.500 | 7991997 | -6.00 | -23.38 |
| VO PART 3.wav | 167.115 | 8021540 | -6.00 | -23.39 |
| VO PART 4.wav | 166.470 | 7990566 | -6.00 | -23.41 |
| VO PART 5.wav | 154.238 | 7403407 | -6.00 | -23.25 |
| VO PART 6.wav | 174.408 | 8371603 | -6.00 | -23.34 |
| VO PART 7.wav | 161.424 | 7748331 | -6.00 | -23.37 |
| VO PART 8.wav | 92.342 | 4432435 | -6.00 | -23.31 |
| VO CLOSING.wav | 48.136 | 2310529 | -6.00 | -23.27 |

Mono meter values are approximately 3 LU below the prior dual-mono stereo monitoring readings because only one identical channel is retained. No normalization was applied.

Verification details:
```json
[
  {
    "name": "VO OPENING.wav",
    "frames": 1949279,
    "seconds": 40.60997916666667,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.285401049161987,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "19bb5fc553c9b748c1fcdad2e1490982180c96890163f5cd80a476f0be1320cd",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO OPENING.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO OPENING.wav"
  },
  {
    "name": "VO PART 1.wav",
    "frames": 2739758,
    "seconds": 57.078291666666665,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.404856105217934,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "2ba4daaa20a52b4242e48f8a4c6e1bdcee83abc55c47500c3ee2a1c25cecdba0",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 1.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 1.wav"
  },
  {
    "name": "VO PART 2.wav",
    "frames": 7991997,
    "seconds": 166.4999375,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.377061868244656,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "5b306e40f0be967673b0a076fc1d7418798cc095de3663819e682430ff6620a4",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 2.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 2.wav"
  },
  {
    "name": "VO PART 3.wav",
    "frames": 8021540,
    "seconds": 167.11541666666668,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.394863565878957,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "5680453972e3d1f4ece0979978ec6a8d6bbb0bdf7a893d8fb4381cdbccb7cdfa",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 3.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 3.wav"
  },
  {
    "name": "VO PART 4.wav",
    "frames": 7990566,
    "seconds": 166.470125,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.406390173183635,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "225ef006a5b3e2223634f4150ccda32e5be14149a780b3fada75a9da643c2dcb",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 4.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 4.wav"
  },
  {
    "name": "VO PART 5.wav",
    "frames": 7403407,
    "seconds": 154.23764583333335,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.246649329646555,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "22d9368c1ce60decf3b00ff4715f64038d72ba9ef79092c1e4215eba1d7fa51e",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 5.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 5.wav"
  },
  {
    "name": "VO PART 6.wav",
    "frames": 8371603,
    "seconds": 174.40839583333334,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.341784576123157,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "bf32c262e5351aad04b9c29698d3a5b7be09baaab9fccc38768995f53553c3a2",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 6.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 6.wav"
  },
  {
    "name": "VO PART 7.wav",
    "frames": 7748331,
    "seconds": 161.4235625,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.370914607738595,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "1aa8b6fff4bccecb2def32d11b10380d8cce5f0744c4d64268bf8d62b7d874e1",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 7.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 7.wav"
  },
  {
    "name": "VO PART 8.wav",
    "frames": 4432435,
    "seconds": 92.34239583333333,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.308025147021386,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "78c5455bff47ca804a6818132d27c31110e3ca99afb3126ceb263a3cc13e98d3",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO PART 8.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO PART 8.wav"
  },
  {
    "name": "VO CLOSING.wav",
    "frames": 2310529,
    "seconds": 48.13602083333333,
    "sample_rate": 48000,
    "channels": 1,
    "subtype": "FLOAT",
    "peak_dbfs": -6.0,
    "lufs_mono": -23.267510197587757,
    "metadata_chunks_preserved": [
      "JUNK",
      "bext",
      "fact"
    ],
    "sha256": "89d67ae86dc15c99dc73e1d4bd3a1ffc6cda5d1513a4dbc4e3851233bf354930",
    "staged_mono": "C:\\Users\\aries\\AppData\\Local\\Temp\\breeder-approved-export-a35f6c162daa4cc785054411a0a8c027\\VO CLOSING.mono.wav",
    "destination": "D:\\Youtube\\prf_movie\\Breeder_2026\\Voice-Over\\Final\\VO CLOSING.wav"
  }
]
```
