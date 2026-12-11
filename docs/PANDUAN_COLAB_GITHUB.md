# Panduan Colab dan GitHub: Kelompok 7 (Makloni)

Dokumen ini menjelaskan cara tiap anggota menjalankan notebook miliknya di Google Colab, lalu mengunggah hasilnya ke GitHub tanpa saling menimpa pekerjaan.

## 1. Prinsip
- Satu kartu = satu cabang (branch) = satu Pull Request (PR). Jangan bekerja langsung di `main`.
- Tiap anggota meng-commit sendiri dari akun GitHub-nya (riwayat commit ikut menentukan nilai individu; panduan aturan 10). Jangan kirim hasil lewat chat lalu di-commit orang lain.
- Satu notebook satu pemilik. Jangan dua orang mengedit notebook yang sama.
- Paket awal ini **tidak berisi hasil apa pun**: tidak ada model, tabel, grafik, atau keluaran notebook. Semua itu dihasilkan ulang oleh anggota di Colab, sehingga commit dan angkanya benar-benar dari proses anggota. Interpretasi di dalam notebook masih draf AI; pemilik kartu wajib memeriksa dan menulis ulang dengan kata sendiri.
- Pemakaian AI untuk menyusun kode paket ini dicatat di `docs/log_pemakaian_ai.md` (baris 4 sampai 6). Tiap anggota menambahkan baris verifikasinya sendiri.

## 2. Langkah 0: ketua mengunggah paket awal (sekali, di laptop)
Isi folder `repo_awal_untuk_push/` adalah repositori lengkap tanpa hasil. Dua kemungkinan:

**A. Repositori GitHub sudah ada (dari Tahap 1)**
```
git clone https://github.com/<OWNER>/phishing-xgboost-kelompok7.git
cd phishing-xgboost-kelompok7
git checkout -b paket-awal-tahap2-3
# salin ISI folder repo_awal_untuk_push/ ke sini, timpa berkas yang sama (tahap 1 jangan dihapus)
git add -A
git status          # periksa: tidak ada CSV mentah, tidak ada token
git commit -m "Paket awal Tahap 2 dan 3: kode, notebook tanpa keluaran, peluncur Colab, panduan"
git push -u origin paket-awal-tahap2-3
```
Buka PR ke `main`, minta satu anggota meninjau, lalu merge. (Bila sudah ada notebook `01_*` yang berbeda dari paket ini, pertahankan versi repositori kalian.)

**B. Repositori baru**
```
cd repo_awal_untuk_push
git init -b main
git add -A && git commit -m "Paket awal Tahap 2 dan 3"
git remote add origin https://github.com/<OWNER>/phishing-xgboost-kelompok7.git
git push -u origin main
```
Lalu tambahkan keempat anggota lain sebagai collaborator (Settings > Collaborators). Repositori tidak boleh privat saat penilaian, atau dosen diberi akses.

## 3. Setiap anggota: siapkan token GitHub (sekali)
Colab perlu izin untuk push atas nama Anda.
1. GitHub > Settings > Developer settings > Personal access tokens > **Tokens (classic)** > Generate new token.
2. Centang scope **repo**, masa berlaku pendek (misalnya 30 hari). Token klasik dipilih karena token fine-grained umumnya tidak dapat dipakai untuk repositori milik akun lain.
3. Salin token, simpan sementara. **Jangan** menulisnya di sel notebook, grup chat, atau commit. Notebook peluncur meminta token lewat kotak tersembunyi dan tidak menyimpannya.
4. Atur email commit: pakai email yang terdaftar di akun GitHub Anda (Settings > Emails) supaya commit tercatat atas nama Anda.

## 4. Urutan kerja
Tahap 3 baru dimulai setelah **semua** kartu Tahap 2 berstatus Lolos dan di-merge.

| Urutan | Siapa | Peluncur | Prasyarat dari anggota lain |
|---|---|---|---|
| 1 | Aldi | `colab_aldi.ipynb`, `TAHAP = 2` (02b: membuat split) | tidak ada. **Harus selesai dan di-merge lebih dulu** |
| 2 | Fadhila, Lukmanul, Reksa | `TAHAP = 2` (02c, 02a, 02d) | Lukmanul, Fadhila, Reksa tidak butuh split; boleh paralel dengan Aldi |
| 2 | Dzaky | `TAHAP = 2` (02e) | butuh `train.csv`/`test.csv` dari Aldi (sudah di-merge) |
| 3 | Fadhila dan Reksa | `TAHAP = 3` (03a dan 03b) | split dari Aldi |
| 4 | Lukmanul | `TAHAP = 3` (03c) | `models/xgb_best.joblib` dari Reksa (sudah di-merge) |
| 5 | Aldi | `TAHAP = 3` (03d) | `fitur_terpilih.csv` (Lukmanul), `logreg_best.joblib` (Fadhila), `xgb_best.joblib` (Reksa) |
| 6 | Dzaky | `TAHAP = 3` (03e dan 03f) | semua model |

Peluncur mengecek prasyarat dan berhenti dengan daftar berkas yang belum ada bila belum lengkap.

## 5. Cara menjalankan di Colab (sama untuk semua anggota)
1. Buka `https://colab.research.google.com/github/<OWNER>/phishing-xgboost-kelompok7/blob/main/colab/colab_<nama>.ipynb` (atau Colab > File > Open notebook > GitHub). Untuk repositori privat, hubungkan akun GitHub ke Colab lebih dulu.
2. Sel 1: isi `REPO_OWNER`, `GITHUB_USER`, `GIT_NAME`, `GIT_EMAIL`, dan `TAHAP`. Jangan isi token di sini.
3. Jalankan sel dari atas ke bawah. Sel 2 meminta token (ketik, tekan Enter). Sel 4 (Tahap 2) mengunduh dataset dari UCI dan mencocokkan SHA-256 dengan berkas Tahap 1; bila gagal atau hash berbeda, hentikan dan laporkan ke ketua. Alternatif: letakkan CSV di Google Drive dan isi `DRIVE_CSV` di sel itu.
4. Sel 6 menjalankan notebook milik Anda dari awal sampai akhir dan menyimpan keluarannya. Biarkan tab terbuka sampai selesai.
5. Sel 7 menampilkan berkas yang akan di-push. Periksa tidak ada berkas aneh.
6. Sel 8 melakukan commit dan push ke cabang kartu, lalu mencetak tautan PR. Buka tautan itu dan buat PR ke `main`.
7. Pemeriksa (bukan pembuat) menjalankan checklist di akhir notebook, mencatat hasilnya di `docs/log_pemeriksaan.md`, lalu menyetujui PR. Gunakan "Create a merge commit" agar riwayat commit anggota tetap utuh.
8. Tulis ulang interpretasi dengan kata sendiri: buka notebook berkeluaran di Colab dari cabang Anda (Open notebook > GitHub, pilih cabang), ubah sel markdown interpretasi, lalu **File > Save a copy in GitHub** ke cabang yang sama (sebelum PR di-merge).

Catatan: sesi Colab menghapus semua berkas saat terputus. Tidak apa-apa: setelah push, semuanya ada di GitHub.

## 6. Berkas yang di-push tiap anggota

| Anggota | Fase | Notebook | Berkas lain yang ikut di-push |
|---|---|---|---|
| Aldi | Tahap 2 (T2-B) | `02b_korelasi_split_aldi.ipynb` | `data/processed/train.csv` (±46 MB), `test.csv` (±12 MB), `HASH_SPLIT.txt`; `reports/figures/korelasi.png`; `reports/tables/pasangan_korelasi_tinggi.csv`, `pencilan_iqr.csv` |
| Aldi | Tahap 3 (T3-D) | `03d_skenario_d_aldi.ipynb` | `models/logreg_selected.joblib` |
| Fadhila | Tahap 2 (T2-C) | `02c_eda_url_fadhila.ipynb` | 15 grafik `reports/figures/eda_*.png` fitur struktur URL; `reports/tables/eda_ringkas_url.csv` |
| Fadhila | Tahap 3 (T3-A) | `03a_logreg_fadhila.ipynb` | `reports/tables/tuning_logreg.csv`; `models/logreg_best.joblib` |
| Lukmanul | Tahap 2 (T2-A) | `02a_eda_umum_lukmanul.ipynb` | `reports/figures/distribusi_kelas.png`; `reports/tables/statistik_deskriptif.csv` |
| Lukmanul | Tahap 3 (T3-C) | `03c_seleksi_fitur_lukmanul.ipynb` | `reports/tables/importance_xgb.csv`, `kandidat_jumlah_fitur.csv`, `fitur_terpilih.csv`; `models/xgb_selected.joblib` |
| Reksa | Tahap 2 (T2-D) | `02d_eda_halaman_reksa.ipynb` | 10 grafik `reports/figures/eda_*.png` fitur isi halaman; `reports/tables/eda_ringkas_halaman.csv` |
| Reksa | Tahap 3 (T3-B) | `03b_xgboost_reksa.ipynb` | `reports/tables/tuning_xgb.csv`, `tuning_xgb_catatan.txt`, folder `cache_tuning_xgb/` (54 berkas kecil); `models/xgb_best.joblib` (commit segera, Lukmanul menunggu) |
| Dzaky | Tahap 2 (T2-E) | `02e_eda_turunan_dzaky.ipynb` | 6 grafik `reports/figures/eda_*.png` fitur turunan; `reports/tables/korelasi_fitur_turunan.csv` |
| Dzaky | Tahap 3 (T3-E, T3-F) | `03e_evaluasi_dzaky.ipynb`, `03f_ablasi_fitur_turunan_dzaky.ipynb` | `reports/tables/perbandingan_model.csv`, `perbandingan_latih_vs_uji.csv`, `ringkasan_tuning.csv`, `ablasi_cv.csv`, `perbandingan_ablasi.csv`; 4 gambar `reports/figures/cm_*.png` |

Berkas yang dikerjakan dengan tangan (bukan hasil notebook), commit lewat cabang kecil sendiri:
- `docs/catatan_keputusan_preprocessing.md`: Aldi, setelah rapat keputusan (isi kolom Diputuskan oleh dan Tanggal).
- `docs/data_dictionary.csv`: tiap anggota memeriksa baris kelompoknya, mengisi `diperiksa_oleh`, dan memperbaiki deskripsi hanya setelah mencocokkan ke makalah. Edit hanya baris sendiri, merge bergantian agar tidak bentrok.
- `docs/log_pemeriksaan.md`: pemeriksa, setelah menjalankan checklist.
- `docs/log_pemakaian_ai.md`: tiap anggota, tiap kali memakai AI.
- `docs/catatan_konsultasi.md`: Fadhila.

## 7. Yang JANGAN di-push
- CSV mentah `data/raw/*.csv` (sudah diabaikan `.gitignore`; GitHub menolak berkas > 100 MB, dan peringatan muncul mulai 50 MB).
- Token GitHub, kata sandi, atau kunci apa pun.
- Notebook atau hasil milik anggota lain (tiap peluncur hanya meng-`git add` daftar berkasnya sendiri).
- `.ipynb_checkpoints/`, `__pycache__/`.

## 8. Masalah yang mungkin muncul
- **"Prasyarat belum lengkap":** berkas dari anggota lain belum di-merge ke `main`. Minta mereka merge, lalu jalankan peluncur dari sel 2 lagi.
- **Hash CSV berbeda:** jangan lanjut. Pakai berkas UCI dataset 967 yang sama dengan Tahap 1; laporkan ke ketua.
- **Versi pustaka di Colab berbeda** dari yang dipakai pembuat paket (scikit-learn 1.9.1, pandas 3.0.6, xgboost 3.4.1): catat pesan peringatan atau galat; angka bisa sedikit berbeda dan itu harus dilaporkan, bukan disamarkan.
- **Sesi terputus saat tuning XGBoost (Reksa):** jalankan sel 6 lagi dengan `HAPUS_CACHE = False`; kombinasi yang sudah selesai tidak diulang. Pada mesin 1 CPU grid penuh butuh sekitar 17 menit; Colab bisa lebih cepat atau lebih lambat.
- **Push ditolak (bukan collaborator, token salah, masa berlaku habis):** periksa collaborator dan buat token baru.
- **Bentrok saat merge:** biasanya karena dua orang menyentuh berkas yang sama (misalnya `data_dictionary.csv`). Selesaikan di PR, jangan menimpa pekerjaan orang lain.
- **Keputusan duplikat atau proporsi split diubah** setelah paket ini dipakai: split dibuat ulang oleh Aldi (02b), lalu semua notebook yang bergantung (02e dan seluruh Tahap 3) dijalankan ulang oleh pemiliknya.

## 9. Catatan jujur tentang paket ini
- Kode peluncur diuji pada remote Git tiruan di lingkungan non-Colab (clone, jalankan notebook, `git add`, push, merge untuk kelima anggota dan kedua fase). **Belum diuji di Google Colab sungguhan.** Bagian yang khas Colab dan belum teruji: pengunduhan dataset dari UCI (tautan unduhan belum terverifikasi dari sini), `google.colab.drive`, dan autentikasi token ke GitHub.
- Angka hasil di notebook akan keluar dari proses Anda; bandingkan dengan `TAHAP_1_2_3_LENGKAP.zip` (hasil referensi). Selisih kecil bisa muncul karena versi pustaka; selisih besar perlu diselidiki, bukan diabaikan.
