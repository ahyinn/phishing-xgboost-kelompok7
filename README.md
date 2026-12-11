# Deteksi Website Phishing Menggunakan XGBoost pada Dataset PhiUSIIL

Proyek PjBL Mata Kuliah Machine Learning, Program Studi Teknik Informatika, Kelas A.
Dosen pengampu: Marisha Pertiwi, S.Tr.Kom., M.Kom.
Kelompok 7 (Makloni). Ketua: Muhammad Fadhila Arifin (2401020012).

## Anggota
| NIM | Nama |
|---|---|
| 2401020009 | Lukmanul Hakim |
| 2401020012 | Muhammad Fadhila Arifin |
| 2401020024 | Aldi Saputra |
| 2401020028 | Reksa Chiara Ramadhan |
| 2401020035 | Dzaky Ribal Faiz |

## Ringkasan
Klasifikasi biner Phishing vs Legitimate. Metode utama: XGBoost. Baseline: Logistic Regression.
Metrik utama: Recall kelas Phishing (label 0 = Phishing, 1 = Legitimate).
Status: Tahap 3 (pemodelan; hasil model diisi dari notebook, belum ada di README).

## Dataset
- Nama: PhiUSIIL Phishing URL Dataset (UCI Machine Learning Repository, dataset 967)
- Tautan: https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset
- Pembuat: Arvind Prasad dan Shalini Chandra (2024). Lisensi: CC BY 4.0
- Tanggal akses (proposal): 2 Desember 2026. Tanggal unduh tiap anggota: ______
- Letakkan CSV hasil unduhan di `data/raw/` tanpa mengubah isinya.

## Struktur folder
data/raw, data/processed, docs, notebooks, src, models, reports/figures, reports/tables

## Cara menjalankan
Sementara (final di Tahap 4): `pip install -r requirements.txt`; letakkan CSV di `data/raw/`; jalankan notebook berurutan 01, 02a, 02b (Aldi, membuat split), lalu 02c-02e; Tahap 3 berurutan: 03a dan 03b (paralel), 03c (butuh `models/xgb_best.joblib`), 03d (butuh `fitur_terpilih.csv`), 03e (terakhir).

## Colab dan GitHub
Peluncur Colab tiap anggota ada di `colab/`; cara memakainya dan daftar berkas yang di-push ada di `docs/PANDUAN_COLAB_GITHUB.md`.
