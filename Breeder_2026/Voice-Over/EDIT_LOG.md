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

# Retake dan pacing — 17 Desember 2026

15 blok take gagal/pengulangan dibuang dengan mempertahankan versi lengkap yang mengikuti skrip; 56 jeda panjang dirapikan berdasarkan sinyal rendah dan konteks transkrip. Lanjutan beat memakai sekitar 0,55 s, perpindahan fokus 0,80 s, transisi 1,05 s. Jeda lain dipertahankan. Tidak ada fade baru.

Pemilihan take didasarkan pada skrip, transkrip bertimestamp, cue cut, dan pemeriksaan energi waveform; ini belum merupakan review dengar normal-speed. Kesalahan pengenalan ASR tidak dijadikan alasan untuk menghapus ucapan unik.

| Track | Durasi detik | Klip |
|---|---:|---:|
| VO BREEDER OPENING | 46.644 | 6 |
| VO BREEDER PART 1 | 61.531 | 4 |
| VO BREEDER PART 2 | 169.927 | 6 |
| VO BREEDER PART 3 | 173.708 | 6 |
| VO BREEDER PART 4 | 184.108 | 10 |
| VO BREEDER PART 5 | 156.980 | 10 |
| VO BREEDER PART 6 | 178.478 | 14 |
| VO BREEDER PART 7 | 190.550 | 11 |
| VO BREEDER PART 8 | 107.342 | 24 |
| VO BREEDER CLOSING | 51.849 | 4 |

Batas potong retake mengacu pada sampel sumber asli:
```json
[
  {
    "name": "PART 4",
    "start": 1688640,
    "end": 2281920,
    "type": "retake"
  },
  {
    "name": "PART 4",
    "start": 6220560,
    "end": 8410320,
    "type": "retake"
  },
  {
    "name": "PART 5",
    "start": 2803680,
    "end": 5683920,
    "type": "retake"
  },
  {
    "name": "PART 5",
    "start": 6989279,
    "end": 7709999,
    "type": "retake"
  },
  {
    "name": "PART 5",
    "start": 9928560,
    "end": 11395440,
    "type": "retake"
  },
  {
    "name": "PART 6",
    "start": 1908720,
    "end": 3162240,
    "type": "retake"
  },
  {
    "name": "PART 6",
    "start": 4267680,
    "end": 5578800,
    "type": "retake"
  },
  {
    "name": "PART 6",
    "start": 6336719,
    "end": 7202640,
    "type": "retake"
  },
  {
    "name": "PART 6",
    "start": 8347919,
    "end": 11179680,
    "type": "retake"
  },
  {
    "name": "PART 6",
    "start": 13991520,
    "end": 14469359,
    "type": "retake"
  },
  {
    "name": "PART 6",
    "start": 15221520,
    "end": 15957120,
    "type": "retake"
  },
  {
    "name": "PART 7",
    "start": 3781200,
    "end": 4389840,
    "type": "retake"
  },
  {
    "name": "PART 7",
    "start": 5112240,
    "end": 5982240,
    "type": "retake"
  },
  {
    "name": "PART 8",
    "start": 3481439,
    "end": 3877200,
    "type": "retake"
  },
  {
    "name": "CLOSING",
    "start": 1084320,
    "end": 2269440,
    "type": "retake"
  }
]
```

Rincian jeda mengacu pada timeline sesudah retake, sebelum pemendekan jeda:
```json
[{"track":2,"name":"OPENING","start":62640,"end":132960,"gap":2.015,"target":0.55,"context":" hai guys, gimana kabarnya? kembali lagi bersama gue di channel prf movie."},{"track":2,"name":"OPENING","start":394080,"end":439440,"gap":1.495,"target":0.55,"context":" gue doakan semoga kalian sehat-sehat selalu dan gak kurang satu apapun."},{"track":2,"name":"OPENING","start":620640,"end":699600,"gap":2.195,"target":0.55,"context":" oke, seperti biasa dimana gue hadir untuk menemani waktu kebutkalian dengan alur cerita film-film seru."},{"track":2,"name":"OPENING","start":1314720,"end":1359600,"gap":1.485,"target":0.55,"context":" filemin ini bercerita tentang seorang yalemuan muda yang mendatangi sebuah tempat untuk menerima uang sebagai investasi proyek yang tanggah ia kerjakan."},{"track":2,"name":"OPENING","start":1386480,"end":1424640,"gap":1.345,"target":0.55,"context":" filemin ini bercerita tentang seorang yalemuan muda yang mendatangi sebuah tempat untuk menerima uang sebagai investasi proyek yang tanggah ia kerjakan."},{"track":5,"name":"PART 1","start":43680,"end":79920,"gap":1.555,"target":0.8,"context":" filmedi di awal di dengan memperlihatkan sebuah mobil yang tiba di sebuah rumah. di mana saat itu tampak seorang wanita benar-benar cindy di dalam mobil tersebut untuk bernyar per transaksi dan mendemui seorang wanita benar-benar peti."},{"track":5,"name":"PART 1","start":282000,"end":384720,"gap":2.94,"target":0.8,"context":" filmedi di awal di dengan memperlihatkan sebuah mobil yang tiba di sebuah rumah. di mana saat itu tampak seorang wanita benar-benar cindy di dalam mobil tersebut untuk bernyar per transaksi dan mendemui seorang wanita benar-benar peti."},{"track":5,"name":"PART 1","start":774000,"end":798960,"gap":1.32,"target":0.8,"context":" saat itu, peti segera mengajak cindy untuk masuk ke dalam rumah miliknya. entah transaksi macam apa yang akan berdual akukan, namun sebelum melihat barang yang akan cindy beli peti pun memberikan beberapa syarat kepada cindy."},{"track":8,"name":"PART 2","start":1674000,"end":1716000,"gap":1.925,"target":1.05,"context":" singkat cerita malam pun tiba, saat itu kekasih rasal yang menama helipun mengajak rasal untuk makan malam bersama ibunya di rumah heli,"},{"track":8,"name":"PART 2","start":3574080,"end":3618240,"gap":1.47,"target":0.55,"context":" mendener hal tersebut, membuat ibuh heli merasa ragu akan hubungan heli dan rasal."},{"track":8,"name":"PART 2","start":4644480,"end":4684080,"gap":1.875,"target":1.05,"context":" di kesokan hari, heli dan rasal pun tengah membicara kan hubungan mereka akan dibawak mana."},{"track":8,"name":"PART 2","start":6291600,"end":6339840,"gap":2.055,"target":1.05,"context":" di suatu malam, rasal pun dikejutkan saat mendari masa bahwa surat untuk dirinya."},{"track":8,"name":"PART 2","start":7459680,"end":7511760,"gap":1.635,"target":0.55,"context":" sebenarnya itu, di rumah peti, ya pun tengah mendikmati makan malam bersama dengan anak-anak perempuannya."},{"track":11,"name":"PART 3","start":886560,"end":958080,"gap":2.29,"target":0.8,"context":" rasal pun bernihat untuk menemui patti saat itu juga. stelah menempuh perjalanan selama 5 jam lebih, rasal pun akhirnya tiba di rumah patti yang cukup terpencil dari pemukiman kotak, dan setelah bertemu dengan patti,"},{"track":11,"name":"PART 3","start":1993680,"end":2072640,"gap":2.195,"target":0.55,"context":" saat masuk ke dalam rumah, patti pun segera menunjukkan foto budal-benglik patti yang telah berhasil membuat patti mendapatkan segudang panghargaan dari panggilan budal."},{"track":11,"name":"PART 3","start":2754960,"end":2821680,"gap":2.19,"target":0.8,"context":" saat itu, patti bagitu antusias mencari ternak budal yang iya punya kepada rasal, namun rasal pun segera mengajak patti untuk makan malam yang membuat patti menjadi sedikit tercingung,"},{"track":11,"name":"PART 3","start":5400960,"end":5441760,"gap":1.4,"target":0.55,"context":" sambil makan malam rasal pun bertanya kepada patti bagaimana caranya agar bisa menjadi peternak anjing yang baik seperti patti."},{"track":11,"name":"PART 3","start":7730640,"end":7792560,"gap":1.84,"target":0.55,"context":" mendengar penuturan patti yang terakhir, resolupun merasa tak setuju lanteran memang tak ada yang boleh membatasi siapa saja orang yang boleh dan tidak boleh untuk berai produksi."},{"track":14,"name":"PART 4","start":830160,"end":901440,"gap":2.035,"target":0.55,"context":" lentas petipun mejelaskan proyek yang ia jalani selama ini, di mana ternyata, ternyata anak anjing yang ia jalani selama 30 tahun lebih, niatanya sudah ia tinggalkan."},{"track":14,"name":"PART 4","start":1681680,"end":1746240,"gap":1.895,"target":0.55,"context":" petipun menjalaskan rencananya, di mana dirinya, ingin rasal berkembang biak dengan ensili yang sama-sama caddas untuk mendapatkan keterungan bayi yang caddas pula."},{"track":14,"name":"PART 4","start":2879040,"end":2934960,"gap":1.715,"target":0.55,"context":" disat enseli etinya kambuh rasal pun keluar rumah sebentar untuk menanangan diri di dalam mobil."},{"track":14,"name":"PART 4","start":4279680,"end":4370160,"gap":2.435,"target":0.55,"context":" lain kan adalah para ibu yang digunakan oleh peti sebagai wadah berkembang biak untuk bayi bayi yang akan iajual nanti."},{"track":14,"name":"PART 4","start":5674800,"end":5722560,"gap":1.545,"target":0.55,"context":" sati itu sempat terasal terpikirkan untuk menggunakan sperma miliknya sama halnya seperti dibang sperma."},{"track":14,"name":"PART 4","start":6402000,"end":6433440,"gap":1.455,"target":0.8,"context":" lantas rasal juga bertanya apa yang peti lakukan dengan bayi bayi yang peti dapat."},{"track":14,"name":"PART 4","start":7182240,"end":7253760,"gap":2.04,"target":0.55,"context":" sati itu enseli pun berusaha meyakin dengan rasal apabila rasal mau bekerja sama dengan dirinya maka rasal juga telah membantu untuk mengurangi bayi bayi yang akan peti jual, yang meskiter dengan cukup gila."},{"track":14,"name":"PART 4","start":8320800,"end":8409600,"gap":2.4,"target":0.55,"context":" sati rasal masuk ke dalam bermakam bali peti penbertanya apa yang membuat rasal berbahpikiran, rasal pun berkata jika dirinya sangat serius untuk menjalani projekt pendelitiannya dan mendapatkan uang yang akan di investasikan oleh peti."},{"track":17,"name":"PART 5","start":2136960,"end":2209680,"gap":2.065,"target":0.55,"context":" sat itu, rasal pun berkata jika dirinya terasa buk untuk membantu pÃ©ti saat ini,"},{"track":17,"name":"PART 5","start":4067280,"end":4104480,"gap":1.825,"target":1.05,"context":" singkat cerita pagi pun tiba, meski tidur di dalam satu kamar, namun faktanya rasal dan ansley tak benar-benar melakukan hal yang seperti para penonton harapkan,"},{"track":17,"name":"PART 5","start":4984320,"end":5025840,"gap":1.415,"target":0.55,"context":" saat tengah gabut secara tatsengajar rasal pun mendengar suara dari ponsel miliknya,"},{"track":17,"name":"PART 5","start":6246720,"end":6378240,"gap":3.29,"target":0.55,"context":" talama pÃ©tipun memenggirai rasal, pÃ©tipun mengatahui rasal yang telah menyalinap ke dalam kamarnya."},{"track":17,"name":"PART 5","start":7250400,"end":7301760,"gap":1.62,"target":0.55,"context":" menteri hal tersebut, pÃ©tipun berkata jika rasal telah membuang-buang waktu bersama dengan heli yang manduil dan tak secerdasa insli,"},{"track":20,"name":"PART 6","start":1195680,"end":1267200,"gap":2.04,"target":0.55,"context":" tabel selang lama, petipun kembali ke dalam kamar dan merasa cukup senang dengan apa yang rasal akukan."},{"track":20,"name":"PART 6","start":1887600,"end":1918800,"gap":1.45,"target":0.8,"context":" setelah petiper pergi, rasal pun mempertanyakan ansley yang mapu bertahan di kondisi seperti ini."},{"track":20,"name":"PART 6","start":2967600,"end":3031920,"gap":1.89,"target":0.55,"context":" meski ansley dan anak-anak petip yang lain adalah seorang ibu."},{"track":20,"name":"PART 6","start":3728400,"end":3784320,"gap":1.715,"target":0.55,"context":" ansley juga berkata, meski dirinya mendapatkan uang dari hasil bayi yang dijual oleh petip."},{"track":20,"name":"PART 6","start":4885200,"end":4904880,"gap":1.46,"target":1.05,"context":" singkat cerita, esok haripun tiba."},{"track":20,"name":"PART 6","start":4957440,"end":4968480,"gap":1.28,"target":1.05,"context":" singkat cerita, esok haripun tiba."},{"track":20,"name":"PART 6","start":6373200,"end":6413280,"gap":1.385,"target":0.55,"context":" menyadari jika dirinya hanya dianggap sebagai hewan ternak, rasa pun bernyat untuk pergi."},{"track":20,"name":"PART 6","start":7030320,"end":7076880,"gap":1.77,"target":0.8,"context":" saat itu dalam kamera, petipun meminta rasa dan ansley untuk berhubungan di depan mata petipun,"},{"track":20,"name":"PART 6","start":7707360,"end":7766640,"gap":1.785,"target":0.55,"context":" saat petipun keluar kamar, rasa pun bertanya siapa pria tadi yang yali hat?"},{"track":20,"name":"PART 6","start":8449200,"end":8494080,"gap":1.485,"target":0.55,"context":" pendebor polisi dellatang, petipun segalam mengangg ðŸ˜† salah satu anak pentam kawaset"},{"track":23,"name":"PART 7","start":955920,"end":995760,"gap":1.38,"target":0.55,"context":" saat mendengar suara dari dalam kamar, merasa hading raberes, paseh reppun berlihat untuk mengeceknya."},{"track":23,"name":"PART 7","start":1024800,"end":1075920,"gap":1.615,"target":0.55,"context":" saat mendengar suara dari dalam kamar, merasa hading raberes, paseh reppun berlihat untuk mengeceknya."},{"track":23,"name":"PART 7","start":1450080,"end":1542480,"gap":2.475,"target":0.55,"context":" sayangnya, cosette sudah bertindak cepat yang membuat si paseh reppun gira jika russell hanya bersaling kohdari haley dan cuma salah paham saja."},{"track":23,"name":"PART 7","start":3743040,"end":3813840,"gap":2.525,"target":1.05,"context":" singkat cerita, disuatu malam, haley pun mendatangi rumah peti secara diam-diam."},{"track":23,"name":"PART 7","start":4485600,"end":4542000,"gap":1.725,"target":0.55,"context":" karena masuk ke perkaraan rumah secara diam-diam, petipun berhak menodongkan pistoh miliknya kepada haley."},{"track":23,"name":"PART 7","start":5269200,"end":5345040,"gap":2.13,"target":0.55,"context":" haley pun mendatangi keberadaan terasa kepada haley pun mendatangi keberadaan terasa kepada haley."},{"track":23,"name":"PART 7","start":5989200,"end":6028080,"gap":1.36,"target":0.55,"context":" haley pun mendatangi keberadaan terasa kepada haley pun mendatangi keberadaan terasa kepada haley."},{"track":23,"name":"PART 7","start":7750080,"end":7823280,"gap":2.075,"target":0.55,"context":" kemudian, russell pun mendatangi keberadaan terasa enslih yang dikurung diruangkan sebelahnya."},{"track":26,"name":"PART 8","start":239520,"end":250080,"gap":1.27,"target":1.05,"context":" hingga akhirnya, ansley pun tÃ©was ketinginan di dalam walk-in freezer, menggetahui ansley yang tÃ©was, so on tak membuat rasalah merasa sangat bersedih."},{"track":26,"name":"PART 8","start":683760,"end":695760,"gap":1.3,"target":1.05,"context":" di suatu hari, yara pun terlihat kengah membawakan makanan untuk rasal. namun, yara pun mendapat irasal yang seolah tÃ©was karena pendarahan, dan tepat saat perhatian yara melihat sebuah kertas."},{"track":26,"name":"PART 8","start":1402080,"end":1432320,"gap":1.43,"target":0.8,"context":" rupanya, sendih warna rasal pun berhasil, dan setelah membunuh yara, rasal pun berusaha untuk mencari bayi miliknya yang sempat dilahirkan oleh ansley."},{"track":26,"name":"PART 8","start":2678400,"end":2716560,"gap":1.595,"target":0.8,"context":" saat itu, rasal pun menggunakan bayi yang dilahirkan oleh ansley untuk dijadikan sebagai taming dirinya."},{"track":26,"name":"PART 8","start":3013200,"end":3089520,"gap":2.39,"target":0.8,"context":" hingga setelah berhasil menjadukan petip, talama si kecil manol pun datang dan bernihat untuk melampiaskan ke kesalahannya selama ini."},{"track":29,"name":"CLOSING","start":1063440,"end":1109040,"gap":1.5,"target":0.55,"context":" sehingga pesan moral yang bisa diambil dari film ini, masih banyak manusia yang sebagai mahluk yang katanya paling sempurna,"},{"track":29,"name":"CLOSING","start":1910400,"end":1963200,"gap":1.65,"target":0.55,"context":" membunuh, merampas hak orang lain, merampok, koropsi, dan lain sebagainya kesel."}]

```

## Verifikasi render terbaru

10 preview lengkap dirender ulang dari sesi tersimpan: durasi/frame sesuai klip terakhir, 48 kHz float32 stereo dual mono, seluruh sampel finite, tanpa clipping. Loudness -20.43 sampai -20.26 LUFS; estimasi true peak tertinggi -5.88 dBTP. Sesi dibuka ulang tanpa missing media. Total durasi rekaman 1767.97 s menjadi 1321.12 s. Ini verifikasi teknis, bukan klaim review dengar.
