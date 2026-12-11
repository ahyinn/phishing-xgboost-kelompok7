# Catatan Keputusan Pra-pemrosesan (Tahap 2, T2-B)

> Status: **DRAF USULAN**, bukti angka sudah diisi dari notebook yang dijalankan pada dataset asli (hash SHA-256 `a236549c...06d1c6`, cocok dengan T1-B). Kolom "Diputuskan oleh" dan "Tanggal" sengaja kosong. Keputusan baru sah setelah dibahas di rapat kelompok dan diisi oleh Aldi. Angka di kolom bukti harus diganti dengan angka dari notebook Anda. Dosen belum menjawab pertanyaan konsultasi (`catatan_konsultasi.md`).

| No | Keputusan (usulan) | Alasan | Bukti (notebook, sel) | Diputuskan oleh | Tanggal |
|---|---|---|---|---|---|
| 1 | Duplikat: hapus URL duplikat (pertahankan satu baris per URL, `keep="first"`) **sebelum** split. Alternatif: pertahankan dan periksa tumpang tindih URL di K08. | T1-B (`hasil_cek_awal.md`): baris duplikat penuh 0, URL duplikat 425, semuanya berlabel Phishing, tidak ada label bertentangan. URL sama di latih dan uji dapat membuat Recall Phishing terlihat terlalu bagus. Baris tertahan mana pun sama sahih karena fitur antar baris bisa berbeda (`02a`, sel rincian URL duplikat). | 01_cek_awal; 02a (425 URL duplikat, 850 baris, semua Phishing; fitur berbeda antar baris di 100% kelompok); 02b (setelah dihapus: 235.370 baris, tidak ada URL sama di latih dan uji) | | |
| 2 | Nilai kosong: tidak ada, sudah diperiksa sendiri. Tidak ada imputasi. | T1-B: total nilai kosong 0. Dikonfirmasi ulang di 02a. | 01_cek_awal; 02a sel K02 | | |
| 3 | Pencilan: tidak dihapus. | Penghapusan mengubah data yang dievaluasi. Model pohon umumnya tidak sensitif terhadap skala; Logistic Regression ditangani standarisasi di Pipeline (Tahap 3). | 02b (20 kolom ber-IQR 0; pencilan terbanyak pada kolom 0/1) | | |
| 4 | Kolom teks (URL, Domain, Title) dan TLD: sementara **tidak dipakai**; model memakai kolom numerik. FILENAME diabaikan. | Rencana awal proposal. Menunggu dosen (pertanyaan 2). Opsi lengkap di `opsi_kolom_teks.md`. | 01_kolom_teks_aldi | | |
| 5 | Split 80:20, stratified menurut `label`, `RANDOM_STATE = 42`, dibuat sekali oleh Aldi setelah keputusan 1. | Rencana proposal. Menunggu dosen (pertanyaan 1): bila proporsi berubah, split diulang **sebelum** Tahap 3 dimulai, lalu semua orang memakai berkas baru. | 02b: latih 188.296, uji 47.074, proporsi kelas 0,5729/0,4271 di keduanya; `HASH_SPLIT.txt` | | |
| 6 | Standarisasi tidak dilakukan di Tahap 2. Scaler dipelajari dari data latih di dalam Pipeline (Tahap 3). | Mencegah kebocoran data (aturan 4). | 02e: selisih rerata scaler dengan data latih 0,0 dan dengan data uji 467,6 | | |
| 7 | Fitur turunan dan fitur berkorelasi tinggi: tidak dibuang di Tahap 2. | Pengaruh fitur turunan diuji lewat perbandingan model di Tahap 3 (pertanyaan 3). Pembuangan fitur, bila ada, hanya berdasar data latih. | 02b: hanya 2 pasangan |r| >= 0,9; 02e: `URLSimilarityIndex` = 100 pada semua Legitimate | | |

## Kolom yang belum ada di Lampiran B panduan (pemetaan usulan, konfirmasi di rapat)
- **Turunan (Dzaky):** `URLSimilarityIndex`, `DomainTitleMatchScore` (di samping empat fitur turunan di proposal).
- **Struktur URL (Fadhila):** `TLDLength`, `ObfuscationRatio`, `NoOfObfuscatedChar`, rasio dan hitungan huruf/digit/karakter khusus.
- **Isi halaman (Reksa):** `LineOfCode`, `LargestLineLength`, `Robots`, `NoOfSelfRedirect`, `NoOfURLRedirect`, `HasDescription`, `HasSocialNet`, `HasSubmitButton`, `Bank`, `Pay`, `Crypto`, `HasCopyrightInfo`, `NoOfCSS`, `NoOfSelfRef`, `NoOfEmptyRef`, `NoOfExternalRef`.
- Total 18 + 6 + 26 = 50 fitur numerik; ditambah 5 kolom teks dan `label` = 56 kolom.

## Catatan temuan dari Tahap 1 yang memengaruhi Tahap 2
- Notebook `01_cek_awal_lukmanul` pada versi lama memanggil `df.duplicated()` tanpa mengeluarkan FILENAME. Pastikan versi final memakai sel yang sudah diperbaiki (lihat `LIHAT_DULU.md`).

## PERHATIAN: notebook Tahap 2 dan 3 dijalankan dengan keputusan SEMENTARA
Notebook 02b dijalankan dengan `KEPUTUSAN_DUPLIKAT = "hapus_url_duplikat"` (usulan no. 1) dan 80:20 (usulan no. 5), supaya Tahap 3 bisa berjalan. Bila rapat memutuskan lain (misalnya `"pertahankan"`) atau dosen mengubah proporsi split, maka **split harus dibuat ulang dan seluruh notebook 02e dan 03a-03f dijalankan ulang**, karena semua model dan tabel bergantung pada split itu. Karena itu keputusan nomor 1 dan 5 sebaiknya ditetapkan sebelum angka dari paket ini dikutip ke laporan.

## Temuan yang perlu dibahas di rapat dan ke dosen (pertanyaan 3)
- `URLSimilarityIndex` bernilai tepat 100 pada seluruh 134.850 baris Legitimate (02e). Pada model XGBoost fitur ini menyumbang 98,4% gain (03c).
- Tanpa fitur itu, model tetap sangat baik (Recall uji 0,9986 sampai 0,9990, 03f). Dataset tampak hampir terpisah sempurna oleh beberapa kelompok fitur.
- Penilaian dosen menghargai analisis jujur di atas skor tinggi; laporan sebaiknya memuat temuan ini dan pembandingan 03f (bila dosen setuju).
