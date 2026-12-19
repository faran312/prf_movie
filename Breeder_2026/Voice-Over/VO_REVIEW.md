## LATEST OWNER DECISION: ORIGINAL NATURAL PITCH

Owner disliked the heavier voice and explicitly requested the previous pitch. All pitch-shift inserts have been removed and the original six insert chains including pre-pitch trim restored. Do not reapply the -1.2 semitone setting based on historical notes. All clips, cut boundaries, fades, gains and timeline positions preserved. Ten Final WAV masters have been regenerated and replaced with the natural-pitch version: 48 kHz Float32 mono, normalize and dither off. Native stereo channels verified identical; one retained sample-for-sample; RIFF metadata preserved and hashes verified. Earlier heavy-pitch final files retained in a task-specific temporary archive. EXPORT_REPORT.md reflects the replacement. The single native session has been reopened with zero pitch-shift inserts and no missing media.

## Latest handoff: approved VO exported

Owner approved the heavier voice and requested all ten exports. Final now contains VO OPENING.wav, VO PART 1.wav through VO PART 8.wav, and VO CLOSING.wav, verified 48 kHz 32-bit float mono. Full verification and hashes are in EXPORT_REPORT.md. Native pitch settings previously approved by the owner were restored after discovering a saved copy had reverted to the earlier six-insert chain; every clip matched the approved pitch snapshot exactly before restoration. Export includes pitch -1.2 semitones and matched level settings. Saved native session remains Opening soloed; export isolation was performed in separate offline CLI instances and did not change that saved state. Only one .scraft remains in the project. Earlier pending-export statements below are historical.

Latest state: heavier-voice pitch setting enabled on all 10 tracks (-1.2 semitones), levels rematched; timing unchanged. See EDIT_LOG.md. Earlier pitch/loudness measurements below are historical.

Latest timing follows the owner edit saved at 18:50:03 on 17 December 2026. All user source cuts preserved; see EDIT_LOG.md for current duration and verification. Older timestamps below are historical.

Latest state: manual Opening cuts preserved and retimed, further low-energy cleanup applied to other tracks. See EDIT_LOG.md for current details. Older measurements and candidate timestamps below describe earlier versions.

# Status terbaru

Retake dan pacing sudah diedit. Lihat [EDIT_LOG.md](EDIT_LOG.md) untuk keputusan dan durasi terbaru. Catatan di bawah adalah hasil analisis SEBELUM edit; waktu dan status kandidat di bawah sudah tidak berlaku untuk sesi terbaru. Review dengar tetap diperlukan sebelum persetujuan master.

# Breeder 2026 — Pemeriksaan voice-over

Status: pass teknis awal selesai. Review dengar, keputusan retake, dan penyesuaian pacing per cerita masih diperlukan sebelum persetujuan master. Tidak ada ucapan yang dihapus berdasarkan ASR.

## Sesi dan sumber

- Sesi kerja: `Breeder 2026 - Voice-Over.scraft`.
- Hanya sesi utama yang dipertahankan di proyek, sesuai permintaan pemilik. Cadangan dipindahkan ke folder temp; jalur arsip dicatat di WORK_LOG.md. Rekaman asli di Raw/ tetap tersedia.
- `Raw/` mempertahankan 10 rekaman AAC asli; `Audio Files/` berisi WAV yang dibuat dan dirujuk SoundCraft.
- `Final/` belum berisi master yang disetujui.

## Verifikasi teknis

SoundCraft CLI 0.21.0 Windows, sesi 48 kHz Float32. Sesi telah dibuka ulang dengan semua media loaded. Setiap track dimulai pada nol. Opening disolo untuk review; seluruh track lain tetap tersedia.

Pembersihan native menggunakan Slip, −46 dBFS, quiet minimum 220 ms, padding 80 ms sebelum dan 125 ms sesudah audio. Semua sampel yang dilepas mempunyai peak di bawah −46 dBFS; posisi sumber dan panjang 75 klip yang dipertahankan diverifikasi. Tidak ada fade baru. Jeda narasi di luar daerah yang terdeteksi ini masih perlu review semantik; tidak semuanya adalah digital silence.

Efek editable: EQ HPF 72 Hz, 12 dB/oct; expander −42 dB, 2:1, range 12 dB, attack 2 ms, hold 80 ms, release 160 ms; compressor −22 dB, 2.3:1, attack 9 ms, release 115 ms; de-esser 6.2 kHz, range 2.8 dB, threshold −30 dB; trim disesuaikan per track; maximizer ceiling −3 dB pada track.

Tabel di bawah adalah hasil monitoring stereo SoundCraft (dual mono), bukan master mono final. Nilai true peak merupakan estimasi oversampling 4×. Seluruh preview finite dan bebas full-scale clipping.

| Bagian | Durasi sumber | Durasi sesi | Klip | Raw LUFS | Preview LUFS | Estimasi dBTP |
|---|---:|---:|---:|---:|---:|---:|
| OPENING | 00:52.45 | 00:52.43 | 1 | -21.90 | -20.39 | -5.96 |
| PART 1 | 01:04.95 | 01:04.95 | 1 | -22.69 | -20.40 | -5.97 |
| PART 2 | 02:54.64 | 02:54.64 | 1 | -22.79 | -20.40 | -5.93 |
| PART 3 | 03:00.37 | 03:00.37 | 1 | -22.93 | -20.41 | -5.95 |
| PART 4 | 04:12.96 | 04:12.96 | 3 | -22.91 | -20.40 | -5.88 |
| PART 5 | 04:29.56 | 04:29.52 | 13 | -23.19 | -20.41 | -5.91 |
| PART 6 | 05:43.49 | 05:43.48 | 23 | -22.43 | -20.40 | -5.84 |
| PART 7 | 03:51.76 | 03:51.74 | 5 | -22.27 | -20.41 | -5.93 |
| PART 8 | 01:59.12 | 01:59.07 | 21 | -22.07 | -20.41 | -5.95 |
| CLOSING | 01:18.67 | 01:18.59 | 6 | -21.86 | -20.39 | -5.96 |

## Kandidat retake dan pacing

Transkrip dibuat lokal dengan faster-whisper multilingual `base`, CPU int8, language `id`, beam size 3, word timestamps dan VAD. ASR masih keliru mengenali sejumlah kata, nama, dan kalimat akhir; transkrip merupakan petunjuk pemeriksaan, bukan teks skrip yang dikoreksi atau persetujuan pemotongan. Semua waktu berikut sudah dikurangi pergeseran awal track. Cocokkan dengan skrip Markdown dan dengarkan sumber sebelum menghapus take.

### OPENING

Tidak ada kandidat duplikasi kuat dari pemeriksaan otomatis ini. Ini bukan jaminan bahwa rekaman bebas retake.


Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:06.97 | 00:09.46 | 2.49 s | Gue doakan semoga kalian sehat-sehat selalu dan gak kurang satu apapun. |
| 00:12.60 | 00:14.91 | 2.31 s | Oke, seperti biasa dimana gue hadir untuk menemani waktu kebutkalian dengan alur cerita film-film seru. |
| 00:25.51 | 00:29.91 | 4.40 s | Filemin ini bercerita tentang seorang yalemuan muda yang mendatangi sebuah tempat untuk menerima uang sebagai investasi proyek yang tanggah ia kerjakan. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 1

Tidak ada kandidat duplikasi kuat dari pemeriksaan otomatis ini. Ini bukan jaminan bahwa rekaman bebas retake.


Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:15.85 | 00:18.69 | 2.84 s | Saat itu, peti segera mengajak Cindy untuk masuk ke dalam rumah miliknya. Entah transaksi macam apa yang akan berdual akukan, namun sebelum melihat barang yang akan Cindy beli peti pun memberikan beberapa syarat kepada Cindy. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 2

Tidak ada kandidat duplikasi kuat dari pemeriksaan otomatis ini. Ini bukan jaminan bahwa rekaman bebas retake.


Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:34.47 | 00:36.92 | 2.45 s | Singkat cerita malam pun tiba, saat itu kekasih rasal yang menama helipun mengajak rasal untuk makan malam bersama ibunya di rumah heli, |
| 00:54.34 | 00:56.22 | 1.88 s | Saat tengah makan malam, rasal pun memberikan madu asli kepada ibuh heli sebagai kadu dari hasil riset pendelitiannya saat itu. |
| 01:13.58 | 01:16.47 | 2.89 s | Mendener hal tersebut, membuat ibuh heli merasa ragu akan hubungan heli dan rasal. |
| 01:36.37 | 01:39.36 | 2.99 s | Di kesokan hari, heli dan rasal pun tengah membicara kan hubungan mereka akan dibawak mana. |
| 02:10.02 | 02:12.87 | 2.85 s | Di suatu malam, rasal pun dikejutkan saat mendari masa bahwa surat untuk dirinya. |
| 02:34.61 | 02:37.34 | 2.73 s | Sebenarnya itu, di rumah peti, ya pun tengah mendikmati makan malam bersama dengan anak-anak perempuannya. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 3

Tidak ada kandidat duplikasi kuat dari pemeriksaan otomatis ini. Ini bukan jaminan bahwa rekaman bebas retake.


Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:41.21 | 00:43.43 | 2.22 s | Saat masuk ke dalam rumah, Patti pun segera menunjukkan foto budal-benglik Patti yang telah berhasil membuat Patti mendapatkan segudang panghargaan dari panggilan budal. |
| 00:56.85 | 00:59.27 | 2.42 s | Saat itu, Patti bagitu antusias mencari ternak budal yang iya punya kepada rasal, namun rasal pun segera mengajak Patti untuk makan malam yang membuat Patti menjadi sedikit tercingung, |
| 01:17.37 | 01:20.90 | 3.53 s | Saat akan makan malam rasal pun disambut oleh Patti bersama dengan anak anak Patti, di mana salah satu anak Patti yang bernama Enslipun berusaha mendatangan rasal yang terlihat gugup, |
| 01:50.98 | 01:53.39 | 2.41 s | Sambil makan malam rasal pun bertanya kepada Patti bagaimana caranya agar bisa menjadi peternak anjing yang baik seperti Patti. |
| 02:17.17 | 02:19.45 | 2.28 s | Sebenarnya penuturan Patti cukup masuk akal, akan tetapi Patti pun bertanya kepada rasal jika metode yang ialah, |
| 02:26.19 | 02:33.67 | 7.48 s | bahwa bahwa hanya manusia manusia cerdas saja lah yang boleh berai produksi untuk menghasilkan keturunan dan generasi yang lebih baik. |
| 02:40.79 | 02:43.52 | 2.73 s | Mendengar penuturan Patti yang terakhir, resolupun merasa tak setuju lanteran memang tak ada yang boleh membatasi siapa saja orang yang boleh dan tidak boleh untuk berai produksi. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 4

- Cue calon retake 00:46.29–00:47.05: Kat!
- Dugaan pengulangan 02:16.72–02:23.16 dan 02:35.02–02:41.42 (kemiripan ASR 100%).
  - Awal: Namun Enseli pun berkata jika peti tak akan menginginkan heli sebut karena dia angkat tak akan mendapatkan hasil yang maksimal.
  - Berikut: Namun Enseli pun berkata jika peti tak akan menginginkan heli sebut karena dia angkat tak akan mendapatkan hasil yang maksimal.
- Dugaan pengulangan 02:16.72–02:23.16 dan 03:03.91–03:10.07 (kemiripan ASR 100%).
  - Awal: Namun Enseli pun berkata jika peti tak akan menginginkan heli sebut karena dia angkat tak akan mendapatkan hasil yang maksimal.
  - Berikut: Namun Enseli pun berkata jika peti tak akan menginginkan heli sebut karena dia angkat tak akan mendapatkan hasil yang maksimal.
- Dugaan pengulangan 02:35.02–02:41.42 dan 03:03.91–03:10.07 (kemiripan ASR 100%).
  - Awal: Namun Enseli pun berkata jika peti tak akan menginginkan heli sebut karena dia angkat tak akan mendapatkan hasil yang maksimal.
  - Berikut: Namun Enseli pun berkata jika peti tak akan menginginkan heli sebut karena dia angkat tak akan mendapatkan hasil yang maksimal.
- Dugaan pengulangan 02:10.64–02:16.24 dan 02:29.46–02:34.70 (kemiripan ASR 93%).
  - Awal: Sati itu rasal sempat terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma.
  - Berikut: Sati itu rasal pun terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma.
- Dugaan pengulangan 02:10.64–02:16.24 dan 02:57.91–03:03.43 (kemiripan ASR 93%).
  - Awal: Sati itu rasal sempat terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma.
  - Berikut: Sati itu sempat terasal terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma.
- Dugaan pengulangan 02:41.92–02:46.50 dan 03:12.48–03:16.84 (kemiripan ASR 93%).
  - Awal: Lantas rasal pun bertanya apa yang peti lakukan dengan bayi bayi yang peti dapat.
  - Berikut: Lantas rasal juga bertanya apa yang peti lakukan dengan bayi bayi yang peti dapat.
- Dugaan pengulangan 00:36.21–00:45.55 dan 00:48.65–00:57.27 (kemiripan ASR 89%).
  - Awal: Petipun kemudian menjalaskan rencananya, di mana dirinya, ingin rasal berkembang biak dengan ensili yang sama-sama cadas untuk mendapatkan keterungan bayi dan caddas Pula.
  - Berikut: Petipun menjalaskan rencananya, di mana dirinya, ingin rasal berkembang biak dengan ensili yang sama-sama caddas untuk mendapatkan keterungan bayi yang caddas Pula.
- Dugaan pengulangan 02:29.46–02:34.70 dan 02:57.91–03:03.43 (kemiripan ASR 86%).
  - Awal: Sati itu rasal pun terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma.
  - Berikut: Sati itu sempat terasal terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma.

Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:16.87 | 00:20.19 | 3.32 s | Lentas Petipun mejelaskan proyek yang ia jalani selama ini, di mana ternyata, ternyata anak anjing yang ia jalani selama 30 tahun lebih, niatanya sudah ia tinggalkan. |
| 00:34.61 | 00:36.21 | 1.60 s | Petipun kemudian menjalaskan rencananya, di mana dirinya, ingin rasal berkembang biak dengan ensili yang sama-sama cadas untuk mendapatkan keterungan bayi dan caddas Pula. |
| 00:47.05 | 00:48.65 | 1.60 s | Petipun menjalaskan rencananya, di mana dirinya, ingin rasal berkembang biak dengan ensili yang sama-sama caddas untuk mendapatkan keterungan bayi yang caddas Pula. |
| 01:12.09 | 01:14.92 | 2.83 s | Disat Enseli etinya kambuh rasal pun keluar rumah sebentar untuk menanangan diri di dalam mobil. |
| 01:29.30 | 02:01.72 | 32.42 s | Lain kan adalah para ibu yang digunakan oleh peti sebagai wadah berkembang biak untuk bayi bayi yang akan iajual nanti. |
| 02:08.54 | 02:10.64 | 2.10 s | Sati itu rasal sempat terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma. |
| 02:26.82 | 02:29.46 | 2.64 s | Sati itu rasal pun terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma. |
| 02:54.04 | 02:57.91 | 3.87 s | Sati itu sempat terasal terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma. |
| 03:10.07 | 03:12.48 | 2.41 s | Lantas rasal juga bertanya apa yang peti lakukan dengan bayi bayi yang peti dapat. |
| 03:27.36 | 03:29.02 | 1.66 s | Sati itu Enseli pun berusaha meyakin dengan rasal apabila rasal mau bekerja sama dengan dirinya maka rasal juga telah membantu untuk mengurangi bayi bayi yang akan peti jual, yang meskiter dengan cukup gila. |
| 03:51.04 | 03:53.49 | 2.45 s | Sati rasal masuk ke dalam bermakam bali peti penbertanya apa yang membuat rasal berbahpikiran, rasal pun berkata jika dirinya sangat serius untuk menjalani projekt pendelitiannya dan mendapatkan uang yang akan di investasikan oleh peti. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 5

- Cue calon retake 03:33.87–03:34.57: Kat!
- Cue calon retake 03:55.71–03:56.45: Kat!
- Dugaan pengulangan 01:06.75–01:09.57 dan 01:36.00–01:38.60 (kemiripan ASR 100%).
  - Awal: rasal pun dikejurikan oleh Péti yang sudah berada di sana.
  - Berikut: rasal pun dikejurikan oleh Péti yang sudah berada di sana.
- Dugaan pengulangan 01:15.07–01:22.05 dan 01:43.64–01:50.54 (kemiripan ASR 100%).
  - Awal: mengatah huyhal tersebut, Pétipun tak ingin rasal memboculkan praktik illegal yang iya jalan ini dan meminta rasal untuk memberikan ponselnya.
  - Berikut: mengatah huyhal tersebut, Pétipun tak ingin rasal memboculkan praktik illegal yang iya jalan ini dan meminta rasal untuk memberikan ponselnya.
- Dugaan pengulangan 01:31.28–01:35.48 dan 01:59.34–02:03.50 (kemiripan ASR 100%).
  - Awal: Satakan kembali rasal pun melihat banyak kundukan tanah yang tak jauh di dekat sana,
  - Berikut: Satakan kembali rasal pun melihat banyak kundukan tanah yang tak jauh di dekat sana,
- Dugaan pengulangan 01:06.75–01:09.57 dan 02:04.06–02:06.50 (kemiripan ASR 100%).
  - Awal: rasal pun dikejurikan oleh Péti yang sudah berada di sana.
  - Berikut: rasal pun dikejurikan oleh Péti yang sudah berada di sana.
- Dugaan pengulangan 01:36.00–01:38.60 dan 02:04.06–02:06.50 (kemiripan ASR 100%).
  - Awal: rasal pun dikejurikan oleh Péti yang sudah berada di sana.
  - Berikut: rasal pun dikejurikan oleh Péti yang sudah berada di sana.
- Dugaan pengulangan 01:39.24–01:43.34 dan 02:07.10–02:11.06 (kemiripan ASR 100%).
  - Awal: Pétipun berkata jika rasal sudah melangkat aturankan nasuda berani ke luar kamar,
  - Berikut: Pétipun berkata jika rasal sudah melangkat aturankan nasuda berani ke luar kamar,
- Dugaan pengulangan 01:15.07–01:22.05 dan 02:11.46–02:18.28 (kemiripan ASR 100%).
  - Awal: mengatah huyhal tersebut, Pétipun tak ingin rasal memboculkan praktik illegal yang iya jalan ini dan meminta rasal untuk memberikan ponselnya.
  - Berikut: mengatah huyhal tersebut, Pétipun tak ingin rasal memboculkan praktik illegal yang iya jalan ini dan meminta rasal untuk memberikan ponselnya.
- Dugaan pengulangan 01:43.64–01:50.54 dan 02:11.46–02:18.28 (kemiripan ASR 100%).
  - Awal: mengatah huyhal tersebut, Pétipun tak ingin rasal memboculkan praktik illegal yang iya jalan ini dan meminta rasal untuk memberikan ponselnya.
  - Berikut: mengatah huyhal tersebut, Pétipun tak ingin rasal memboculkan praktik illegal yang iya jalan ini dan meminta rasal untuk memberikan ponselnya.

Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:13.94 | 00:16.12 | 2.18 s | Arturan yang kedua, jika besok alam merupakan masa sobor bagi Ansley, |
| 00:30.88 | 00:32.20 | 1.32 s | Setelah Pétip mengantarkan rasal ke dalam kamar Ansley dibati basa aja Haley pun menlefon, |
| 00:44.24 | 00:46.32 | 2.08 s | Sat itu, rasal pun berkata jika dirinya terasa buk untuk membantu Péti saat ini, |
| 00:57.32 | 01:02.05 | 4.73 s | Satakan kembali, rasal pun melihat banyak kundukan tanah yang berada di dekat sana, |
| 01:27.07 | 01:31.28 | 4.21 s | Satakan kembali rasal pun melihat banyak kundukan tanah yang tak jauh di dekat sana, |
| 01:55.84 | 01:59.34 | 3.50 s | Satakan kembali rasal pun melihat banyak kundukan tanah yang tak jauh di dekat sana, |
| 02:24.40 | 02:26.16 | 1.76 s | Singkat cerita pagi pun tiba, meski tidur di dalam satu kamar, namun faktanya rasal dan Ansley tak benar-benar melakukan hal yang seperti para penonton harapkan, |
| 02:39.44 | 02:41.04 | 1.60 s | Singkat cerita pagi pun tiba, meski tidur di dalam satu kamar, namun faktanya rasal dan Ansley tak benar-benar melakukan hal yang seperti para penonton harapkan, |
| 02:58.58 | 03:00.72 | 2.14 s | Saat tengah gabut secara tatsengajar rasal pun mendengar suara dari ponsel miliknya, |
| 03:24.74 | 03:28.19 | 3.45 s | Talama Pétipun memenggirai rasal, Pétipun mengatahui jika rasal telah menginil. |
| 03:54.15 | 03:55.71 | 1.56 s | Kat! |
| 03:56.45 | 03:58.60 | 2.15 s | Talama Pétipun memenggirai rasal, Pétipun mengatahui rasal yang telah menyalinap ke dalam kamarnya. |
| 04:16.22 | 04:17.70 | 1.48 s | Menteri hal tersebut, Pétipun berkata jika rasal telah membuang-buang waktu bersama dengan heli yang manduil dan tak secerdasa insli, |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 6

- Cue calon retake 00:53.24–00:59.30: Ansley juga berkata, jika diam-diam dirinya sering memeluk para bayi yang disimpan diruganan-gudang untuk kat.
- Cue calon retake 03:36.81–03:36.95: Kat.
- Cue calon retake 04:57.00–05:00.96: lantas Ansley pun berkata jika Petipun, kat.
- Cue calon retake 05:23.41–05:24.05: umgh, kat.
- Dugaan pengulangan 00:40.56–00:45.34 dan 01:06.56–01:11.34 (kemiripan ASR 100%).
  - Awal: Setelah Petiper pergi, rasal pun mempertanyakan Ansley yang mapu bertahan di kondisi seperti ini.
  - Berikut: Setelah Petiper pergi, rasal pun mempertanyakan Ansley yang mapu bertahan di kondisi seperti ini.
- Dugaan pengulangan 00:45.88–00:50.08 dan 01:11.92–01:16.24 (kemiripan ASR 100%).
  - Awal: Ansley pun berkata, jika dirinya hanya dituglaskan untuk mengikuti perintah Petip.
  - Berikut: Ansley pun berkata, jika dirinya hanya dituglaskan untuk mengikuti perintah Petip.
- Dugaan pengulangan 01:33.78–01:38.46 dan 02:00.03–02:04.27 (kemiripan ASR 100%).
  - Awal: Namun, Petip melarang keras mereka semua untuk memeluk bayi bayi hasil reproduksi mereka.
  - Berikut: Namun, Petip melarang keras mereka semua untuk memeluk bayi bayi hasil reproduksi mereka.
- Dugaan pengulangan 03:29.65–03:34.65 dan 04:10.56–04:15.86 (kemiripan ASR 100%).
  - Awal: Tak ingin terbongkar, rasa pun berbohong dengan mengatakan jika dirinya memang ejakulasi di sini.
  - Berikut: Tak ingin terbongkar, rasa pun berbohong dengan mengatakan jika dirinya memang ejakulasi di sini.
- Dugaan pengulangan 04:52.02–04:56.52 dan 05:02.92–05:06.80 (kemiripan ASR 96%).
  - Awal: saat Petipun keluar kamar, rasa pun bertanya siapa pria yang tadi yang yali hat?
  - Berikut: saat Petipun keluar kamar, rasa pun bertanya siapa pria tadi yang yali hat?
- Dugaan pengulangan 01:38.86–01:45.14 dan 02:04.75–02:10.83 (kemiripan ASR 95%).
  - Awal: Hal tersebut di kerenakan, Petip tak ingin terjadi kontak batin antara para bayi yang diadopsi dengan para ibu kandungnya.
  - Berikut: Hal tersebut di kerenakan, Petip tak ingin terjadi kontak batin antara para bayi yang akan diadopsi dengan ibu kandungnya.
- Dugaan pengulangan 03:41.19–03:46.71 dan 03:57.32–04:02.68 (kemiripan ASR 92%).
  - Awal: saat itu, Petipun kembali memberikan makanan berprotentigi untuk meningkatkan jumlah seles permar rasa.
  - Berikut: Petipun kembali memberikan makanan berprotentigi untuk meningkatkan jumlah seles permar rasa.
- Dugaan pengulangan 01:46.74–01:49.82 dan 01:56.89–01:59.61 (kemiripan ASR 86%).
  - Awal: Meski Ansley dan anak anak Petip yang lain adalah seorang ibu.
  - Berikut: Meski Ansley dan anak-anak Petip yang lain adalah seorang ibu.

Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:24.52 | 00:27.22 | 2.70 s | Tabel selang lama, Petipun kembali ke dalam kamar dan merasa cukup senang dengan apa yang rasal akukan. |
| 00:38.62 | 00:40.56 | 1.94 s | Setelah Petiper pergi, rasal pun mempertanyakan Ansley yang mapu bertahan di kondisi seperti ini. |
| 00:59.30 | 01:06.56 | 7.26 s | Setelah Petiper pergi, rasal pun mempertanyakan Ansley yang mapu bertahan di kondisi seperti ini. |
| 01:27.58 | 01:29.62 | 2.04 s | Yang meski Ansley dan anak anak Petip dan yang lainnya adalah seorang ibu. |
| 01:45.14 | 01:46.74 | 1.60 s | Meski Ansley dan anak anak Petip yang lain adalah seorang ibu. |
| 01:54.40 | 01:56.89 | 2.49 s | Meski Ansley dan anak-anak Petip yang lain adalah seorang ibu. |
| 02:10.83 | 02:13.13 | 2.30 s | saat itu, Ansley juga berkata jika dirinya mendapatkan uang dari hasil bayi bayi yang dijual oleh Petip. |
| 02:26.81 | 02:30.61 | 3.80 s | Ansley juga berkata, meski dirinya mendapatkan uang dari hasil bayi yang dijual oleh Petip. |
| 02:52.87 | 03:25.69 | 32.82 s | Terperhubungan dengan Ansley, rasa hanya melakukannya dengan sangat cepat. |
| 03:35.41 | 03:36.81 | 1.40 s | Kat. |
| 03:36.95 | 03:38.73 | 1.78 s | Singkat cerita, esok haripun tiba. |
| 03:51.61 | 03:55.36 | 3.75 s | Singkat cerita, esok haripun tiba. |
| 04:22.96 | 04:24.99 | 2.03 s | Menyadari jika dirinya hanya dianggap sebagai hewan ternak, rasa pun bernyat untuk pergi. |
| 04:36.13 | 04:39.16 | 3.03 s | saat itu dalam kamera, Petipun meminta rasa dan Ansley untuk berhubungan di depan mata Petipun, |
| 04:50.56 | 04:52.02 | 1.46 s | saat Petipun keluar kamar, rasa pun bertanya siapa pria yang tadi yang yali hat? |
| 05:00.96 | 05:02.92 | 1.96 s | saat Petipun keluar kamar, rasa pun bertanya siapa pria tadi yang yali hat? |
| 05:16.02 | 05:18.93 | 2.91 s | pendebor polisi dellatang, petipun segalam menganggil salah satu anak yang pernah men�ai kok. |
| 05:24.05 | 05:26.97 | 2.92 s | benda ngapilis yang datang, petipun segalam menganggil salah satu anak pentam kawaset untuk mengjaga rasa. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 7

- Dugaan pengulangan 01:47.44–01:52.68 dan 02:05.50–02:10.68 (kemiripan ASR 93%).
  - Awal: Kernah masuk ke perkaraan rumah secara diam-diam, Petipun berhak menodongkan pistoh miliknya kepada Haley.
  - Berikut: Karena masuk ke perkaraan rumah secara diam-diam, Petipun berhak menodongkan pistoh miliknya kepada Haley.
- Dugaan pengulangan 01:56.48–02:02.14 dan 02:14.74–02:19.98 (kemiripan ASR 93%).
  - Awal: Dimana dirinya tak percaya jika Russell telah bersalingku seperti apa yang diceritakan pasirif sebelumnya.
  - Berikut: Dimana dirinya tak percaya Russell telah bersalingku seperti apa yang diceritakan oleh pasirif sebelumnya.

Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:19.70 | 00:22.69 | 2.99 s | Saat mendengar suara dari dalam kamar, merasa hading raberes, Paseh Reppun berlihat untuk mengeceknya. |
| 00:27.87 | 00:33.48 | 5.61 s | Sayangnya, Cosette sudah bertindak cepat yang membuat si Paseh Reppun gira jika Russell hanya bersaling kohdari Haley dan cuma salah paham saja. |
| 00:46.50 | 00:48.99 | 2.49 s | Singkat cerita, 298 Haripun berlalu. |
| 01:06.47 | 01:07.91 | 1.44 s | Dimana sebenarnya, Peti sangat menghindari cara tersebut, namun karena Russell cukup interdan akan memberikan calon bayi-bayi yang baik, |
| 01:17.59 | 01:20.60 | 3.01 s | Disuatu malam, Haley pun mendatangi rumah Peti secara diam-diam, dimadai dirinya masih merasa yakin jika ada yang tak beres di sana. |
| 01:30.12 | 01:32.70 | 2.58 s | Singkat cerita, disuatu malam, Haley pun mendatangi rumah Peti secara diam-diam. |
| 01:45.68 | 01:47.44 | 1.76 s | Kernah masuk ke perkaraan rumah secara diam-diam, Petipun berhak menodongkan pistoh miliknya kepada Haley. |
| 02:03.34 | 02:05.50 | 2.16 s | Karena masuk ke perkaraan rumah secara diam-diam, Petipun berhak menodongkan pistoh miliknya kepada Haley. |
| 02:19.98 | 02:53.19 | 33.21 s | Haley pun mendatangi keberadaan terasa kepada Haley pun mendatangi keberadaan terasa kepada Haley. |
| 02:55.99 | 02:57.51 | 1.52 s | Singkat cerita di suatu hari, Enslipun berniat untuk melepaskan Russell dari dalam bencerannya. |
| 03:11.63 | 03:14.00 | 2.37 s | Kemudian, Russell pun mendatangi keberadaan terasa Enslih yang dikurung diruangkan sebelahnya. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### PART 8

- Dugaan pengulangan 01:13.64–01:19.98 dan 01:21.28–01:28.24 (kemiripan ASR 94%).
  - Awal: Saat rasal akan menembak Petipun menjelaskan jika dirinya bernihat untuk memberikan ceknya kepada rasal setelah rasal.
  - Berikut: Saat rasal akan menembak Petipun menjelaskan jika dirinya bernihat untuk memberikan ceknya kepada rasal setelah bayi rasal terjual.

Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:04.65 | 00:06.53 | 1.88 s | Hingga akhirnya, Ansley pun téwas ketinginan di dalam walk-in freezer, menggetahui Ansley yang téwas, so on tak membuat rasalah merasa sangat bersedih. |
| 00:13.95 | 00:16.68 | 2.73 s | Di suatu hari, Yara pun terlihat kengah membawakan makanan untuk rasal. Namun, Yara pun mendapat irasal yang seolah téwas karena pendarahan, dan tepat saat perhatian Yara melihat sebuah kertas. |
| 00:26.78 | 00:31.29 | 4.51 s | Rupanya, sendih warna rasal pun berhasil, dan setelah membunuh Yara, rasal pun berusaha untuk mencari bayi miliknya yang sempat dilahirkan oleh Ansley. |
| 00:39.29 | 00:42.86 | 3.57 s | Hingga akhirnya, rasal pun bisa melihat bayi miliknya yang dilahirkan oleh Ansley, namun tak lama, Petipun datang dan menanyakan bagaimana rasal bisa keluar dari ruangannya. |
| 00:55.28 | 00:56.70 | 1.42 s | Saat itu, rasal pun menggunakan bayi yang dilahirkan oleh Ansley untuk dijadikan sebagai taming dirinya. |
| 01:02.20 | 01:04.70 | 2.50 s | Hingga setelah berhasil menjadukan Petip, talama si kecil manol pun datang dan bernihat untuk melampiaskan ke kesalahannya selama ini. |
| 01:11.74 | 01:13.64 | 1.90 s | Saat rasal akan menembak Petipun menjelaskan jika dirinya bernihat untuk memberikan ceknya kepada rasal setelah rasal. |
| 01:19.98 | 01:21.28 | 1.30 s | Saat rasal akan menembak Petipun menjelaskan jika dirinya bernihat untuk memberikan ceknya kepada rasal setelah bayi rasal terjual. |
| 01:35.00 | 01:37.78 | 2.78 s | Singkat cerita beberapa tahun pun berlalu, kini rasal pun berhasil menjadi peryasak ses dengan proyek pendelitiannya. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

### CLOSING

- Cue calon retake 00:34.43–00:42.11: Kat. Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia sebagai mahluk yang katanya paling sempurna,
- Dugaan pengulangan 00:23.87–00:29.49 dan 00:34.43–00:42.11 (kemiripan ASR 97%).
  - Awal: Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia sebagai mahluk yang katanya paling sempurna,
  - Berikut: Kat. Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia sebagai mahluk yang katanya paling sempurna,
- Dugaan pengulangan 00:23.87–00:29.49 dan 00:47.87–00:54.15 (kemiripan ASR 97%).
  - Awal: Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia sebagai mahluk yang katanya paling sempurna,
  - Berikut: Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia yang sebagai mahluk yang katanya paling sempurna,
- Dugaan pengulangan 00:34.43–00:42.11 dan 00:47.87–00:54.15 (kemiripan ASR 95%).
  - Awal: Kat. Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia sebagai mahluk yang katanya paling sempurna,
  - Berikut: Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia yang sebagai mahluk yang katanya paling sempurna,

Jeda kandidat untuk diperiksa dalam konteks cerita:

| Akhir frase | Awal frase berikut | Jeda ASR | Sesudah jeda |
|---|---|---:|---|
| 00:21.48 | 00:23.87 | 2.39 s | Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia sebagai mahluk yang katanya paling sempurna, |
| 00:46.11 | 00:47.87 | 1.76 s | Sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia yang sebagai mahluk yang katanya paling sempurna, |
| 00:58.35 | 00:59.55 | 1.20 s | membunuh, merampas hak orang lain, merampok, koropsi, dan lain sebagainya kesel. |

Gunakan sekitar 0,40–0,55 s untuk lanjutan beat, 0,60–0,85 s untuk perpindahan fokus, dan 0,90–1,20 s untuk reveal/transisi sebagai titik awal review. Jendela dialog film dapat lebih panjang. Belum ada pemendekan semantik yang diputuskan otomatis.

## Urutan review berikutnya

1. Solo Opening; dengarkan awal/akhir kata dan batas cleanup pada kecepatan normal.
2. Periksa cue dan duplikasi per bagian terhadap skrip; pilih take utuh yang sesuai. Terapkan penghapusan take terverifikasi dan perpindahan klip sebagai langkah terpisah.
3. Tentukan panjang jeda berdasarkan hubungan kalimat dan kebutuhan cerita. Catat perubahan sampel dan cek semua klip setelahnya.
4. Simpan, buka ulang, dan review kembali sesi terbaru sebelum ekspor.
5. Setelah master disetujui dan diminta, ekspor tiap bagian dari nol sampai klip terakhir sebagai WAV 48 kHz 32-bit float, normalize/dither off. Verifikasi dua kanal identik sebelum mengambil satu kanal untuk mono.

## Lingkungan analisis

Paket: `{"numpy": "2.5.5", "soundfile": "0.14.0", "librosa": "1.1.0", "pyloudnorm": "0.2.0", "faster-whisper": "1.2.1"}`.
Analisis RMS: 960 sampel (20 ms), hop 240 sampel (5 ms), referensi amplitudo penuh 1,0; batas evaluasi −38/−42/−46 dBFS. Meter integrated LUFS memakai pyloudnorm. File analisis dan preview berada di `%TEMP%/breeder-vo-analysis` dan `%TEMP%/breeder-vo-preview`.
Pembacaan WAV untuk ASR menggunakan soundfile dan resampling librosa ke 16 kHz karena decoder PyAV yang terpasang menolak parameter `metadata_errors` dari faster-whisper. Audio asli dan sumber sesi tidak diubah oleh resampling analisis.
Dokumentasi API diperiksa melalui dokumentasi resmi librosa dan kode/README SYSTRAN faster-whisper; Context7 tidak tersedia pada sesi ini.

Rujukan proses: [workflow audio The Sacrifice Game](../../The_Sacrifice_Game/Voice-Over/VOICE_OVER_WORKFLOW.md).
