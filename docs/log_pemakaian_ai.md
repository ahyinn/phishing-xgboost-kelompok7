# Log Pemakaian AI Generatif
Isi setiap kali memakai AI (format mengikuti Lembar Pernyataan Penggunaan AI dosen).

Kolom "Cara verifikasi dan yang diubah" HARUS diisi oleh anggota yang bersangkutan dengan apa yang benar-benar ia lakukan. Baris di bawah baru draf.

| No | Bagian pekerjaan | Layanan AI dan versi | Contoh prompt | Bentuk bantuan | Cara verifikasi dan yang diubah | Anggota |
|---|---|---|---|---|---|---|
| 1 | Pembagian tugas Tahap 1 sampai 5 dan PDF panduan kerja kelompok (kartu tugas, kode siap pakai) | Claude (versi: isi sesuai yang tampil di aplikasi) | "dari ini, bisa kah kamu kasih kelompok saya pembagian tugas dengan rata, adakah tahapan nya?" | Draf pembagian tugas, kartu tugas, dan kode | (isi: apa yang dijalankan dan dicek, apa yang diubah) | Fadhila |
| 2 | Kerangka repositori, README awal, templat catatan, dan draf 4 slide pendahuluan (Tahap 1) | Claude | "tahap 1 fadhila bisa kamu kerjakan?" | Draf dan kode | (isi) | Fadhila |
| 3 | Pengecekan hasil Tahap 1 semua anggota dan draf berkas pelengkap (`hasil_cek_awal.md`, `opsi_kolom_teks.md`, `pencocokan_klaim_xgboost.md`, lembar revisi) | Claude | "cek tahap 1 nya" dan "apa yg kurang bisa kamu lengkapi?" | Pemeriksaan dan draf dokumen | (isi: apa yang dijalankan ulang dan dicocokkan) | Fadhila |

Anggota lain yang memakai AI menambah barisnya sendiri di bawah baris ini.
| 4 | Draf Tahap 2: `src/common.py`, `src/evaluate.py`, notebook 02a-02e, draf `data_dictionary.csv` dan `catatan_keputusan_preprocessing.md` | Claude (isi versi dari aplikasi) | "ini tahap 1, bisakah kamu lanjutkan untuk tahap ke 2 nya?" | Draf kode, notebook, dan dokumen | (isi: apa yang dijalankan pada data asli, apa yang dicocokkan ke makalah, apa yang diubah. Kode hanya diuji pada data tiruan) | (anggota pemilik kartu) |
| 5 | Draf Tahap 3: notebook 03a-03e (Logistic Regression, XGBoost, seleksi fitur, skenario D, evaluasi) | Claude (isi versi dari aplikasi) | "lanjutkan ke tahap 3" | Draf kode dan notebook | (isi: apa yang dijalankan pada data asli, apa yang diubah. Kode hanya diuji pada data tiruan dengan grid XGBoost diperkecil) | (anggota pemilik kartu) |
| 6 | Menjalankan notebook Tahap 2 dan 3 pada dataset asli, menulis DRAF interpretasi di notebook, menambah `03f` (ablasi fitur turunan) dan cache tuning XGBoost | Claude (isi versi dari aplikasi) | "saya minta isi zip nya tu semua progress tahap nya, tahap 2 semua tugas anggota di selesaikan" | Eksekusi kode dan draf interpretasi | (isi: angka mana yang Anda cocokkan ulang dengan menjalankan notebook sendiri, kalimat mana yang Anda tulis ulang) | (semua anggota, sesuai kartu) |
