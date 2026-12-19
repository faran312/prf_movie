# Instruksi AI untuk workspace PRF Movie

Berlaku untuk root ini dan seluruh subfolder project film.

## Wajib dibaca sebelum bekerja

1. Baca [workflow/README.md](workflow/README.md) dan [workflow/MANDATORY_RULES.md](workflow/MANDATORY_RULES.md) pada awal setiap tugas, sebelum menyusun rencana, mengedit, atau melakukan export.
2. Untuk produksi alur film, edit video, audio di FilmCraft, Main, atau export video, baca juga [workflow/FILM_RECAP_WORKFLOW.md](workflow/FILM_RECAP_WORKFLOW.md).
3. Untuk rekaman atau pengolahan VO di SoundCraft, baca juga [workflow/VOICE_OVER_WORKFLOW.md](workflow/VOICE_OVER_WORKFLOW.md).
4. Untuk menulis, merevisi, atau mengecek gaya skrip narasi, wajib baca [workflow/SCRIPT_WRITING_WORKFLOW.md](workflow/SCRIPT_WRITING_WORKFLOW.md), [workflow/PRF_NARRATION_STYLE.md](workflow/PRF_NARRATION_STYLE.md), dan referensi sumber yang ditautkan sebelum mulai menulis. Narasi mengikuti gaya PRF Movie milik pengguna, bukan template rangkuman generik.
5. Sebelum melanjutkan project, baca `WORK_LOG.md`, skrip, dan catatan keputusan terbaru di folder film terkait. Pastikan project dan versi yang akan dikerjakan sesuai.

Folder `workflow/` adalah sumber acuan global yang berlaku. File workflow di lokasi lama hanya pengarah. Jangan bekerja hanya berdasarkan ingatan atau contoh lama tanpa membaca aturan wajib terbaru.

Instruksi eksplisit pengguna yang terbaru berlaku untuk tugas terkait. Contoh dan angka historis di workflow bukan izin untuk mengabaikan aturan wajib. Jika pengguna meminta perubahan aturan global, perbarui dokumen pusat di `workflow/` dan tautan terkait, bukan membuat salinan aturan yang berbeda-beda di tiap film.

## Batas tindakan

- Seluruh edit project dan export media FilmCraft harus memakai **FilmCraft CLI resmi**. Script boleh mengatur pemanggilan CLI dan melakukan analisis baca-saja, tetapi tidak menggantikan editor/encoder untuk hasil final.
- Export atau export ulang video hanya ketika pengguna memintanya. Permintaan memeriksa atau menyesuaikan audio bukan izin untuk export video.
- Pertahankan media asli, edit manual pengguna, dan versi yang telah disetujui. Jangan otomatis mengubah film lain atau hasil lama hanya karena workflow global diperbarui.
- Lihat aturan durasi cuplikan dan jarak sumber yang wajib di `workflow/MANDATORY_RULES.md`; verifikasi sebelum menerima hasil edit.
- Untuk Git/kolaborasi atau perpindahan media, baca [COLLABORATION.md](COLLABORATION.md) dan [workflow/MEDIA_MANAGEMENT.md](workflow/MEDIA_MANAGEMENT.md). Project native tetap masuk Git; media besar dicatat di `<film>/media/manifest.json` masing-masing film (aset bersama di manifest grupnya), bukan manifest gabungan root dan tidak dipindahkan sembarangan. Perbarui manifest film terkait setelah kebutuhan media berubah; gunakan `--film NAMA_FOLDER` agar operasi terarah. Jangan membuat commit dengan identitas rekaan, menetapkan remote, atau push tanpa instruksi yang sesuai.
