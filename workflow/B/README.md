# Asap Karhutla — Prediksi Status Pertumbuhan UMKM (Ringkasan Cepat)

> Angka CV di bawah berasal dari eksperimen di `train`. Angka **holdout** akan diisi setelah `solusi.ipynb` selesai dijalankan.

## 1. Alur besar (pipeline)

```
data_mentah.csv
   │
   ├─ [WAJIB] train_test_split(test_size=0.2, stratify, random_state=42)
   │        train = 5.600 baris   |   holdout = 1.400 baris (dikunci, hanya untuk evaluasi akhir)
   │
   ├─ Cleaning tanpa statistik (aman, aturan tetap)
   │     • rapikan spasi
   │     • samakan penulisan kab/kota: "BANDAR LAMPUNG" → "Bandar Lampung" (30 variasi → 15)
   │
   ├─ Feature engineering (aturan tetap)
   │     • ordinal: Pendidikan (SD/SMP<SMA<Diploma<Sarjana), Internet (Rendah<Sedang<Tinggi),
   │                Pembayaran (Tunai<QRIS<Multi-kanal), Ya/Tidak → 1/0
   │     • log1p: modal, followers, omzet, jarak, ulasan, lama usaha (menjinakkan outlier)
   │     • one-hot: Kabupaten_Kota, Sektor_Usaha
   │
   ├─ Pipeline sklearn (statistik dihitung HANYA dari data latih tiap fold)
   │     • IterativeImputer + MissingIndicator  → isi nilai kosong
   │     • StandardScaler                       → samakan skala
   │
   ├─ Model 1: Ordinal Logit (dibuat sendiri)   ─┐
   ├─ Model 2: CatBoost (di-tuning Optuna)      ─┼─ rata-rata probabilitas 50 : 50
   │                                             ┘
   └─ Prediksi = kelas dengan probabilitas tertinggi → "Asap Karhutla.csv"
```

## 2. Model yang dipakai

| Model                | Peran                             | Kenapa                                                                                                                                                  |
| -------------------- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Ordinal Logit**    | model utama yang mudah dijelaskan | Kelas punya urutan (Menurun < Stabil < Tumbuh). Model ini membuat **1 skor pertumbuhan** dan 2 ambang batas, jadi setiap fitur cukup punya 1 koefisien. |
| **CatBoost (tuned)** | penangkap pola non-linear         | Bagus untuk data tabular dengan kategori, menangani nilai kosong sendiri, dan stabil tanpa banyak tuning.                                               |
| **Ensemble 50:50**   | model final                       | Kesalahan kedua model berbeda, jadi rata-ratanya lebih stabil.                                                                                          |

## 3. Hasil perbandingan (5-fold CV di train, Macro F1)

| Model                           | Macro F1    |
| ------------------------------- | ----------- |
| **Ensemble Ordinal + CatBoost** | **≈ 0,670** |
| CatBoost                        | ≈ 0,667     |
| Ordinal Logit                   | ≈ 0,666     |
| Logistic Regression             | ≈ 0,665     |
| XGBoost                         | ≈ 0,659     |
| LightGBM                        | ≈ 0,657     |
| Random Forest                   | ≈ 0,649     |
| HistGradientBoosting            | ≈ 0,640     |
| Baseline (tanpa cleaning/FE)    | ≈ 0,644     |

**Holdout (evaluasi akhir):** _menunggu run selesai_

## 4. Kenapa bukan alternatif lain? (trade-off singkat)

| Alternatif                               | Plus                    | Minus                                                     | Keputusan                                  |
| ---------------------------------------- | ----------------------- | --------------------------------------------------------- | ------------------------------------------ |
| Logistic Regression biasa                | cepat, mudah dijelaskan | 2 set koefisien terpisah, mengabaikan urutan kelas        | Kalah tipis dari Ordinal, tidak dipakai    |
| LightGBM / XGBoost                       | cepat, populer          | butuh tuning lebih banyak, skor lebih rendah di data ini  | Tidak dipakai                              |
| Random Forest / HGB                      | sederhana               | skor paling rendah                                        | Tidak dipakai                              |
| Neural network                           | fleksibel               | data kecil (5.600 baris), rawan overfit, sulit dijelaskan | Tidak dicoba                               |
| `class_weight="balanced"`                | adil untuk kelas kecil  | skor **turun** ke 0,647                                   | Tidak dipakai                              |
| Tuning ambang per kelas                  | bisa menaikkan Macro F1 | hanya +0,0005 (noise), rawan overfit                      | Tidak dipakai                              |
| Fitur rasio tambahan (omzet/modal, dll.) | lebih banyak informasi  | skor tidak naik                                           | Tidak dipakai (lebih sederhana lebih baik) |
| Imputasi median                          | sederhana               | sedikit kalah dari IterativeImputer                       | Diganti IterativeImputer                   |
| Membuang baris yang kosong               | sederhana               | kehilangan ±25% data                                      | Tidak dipakai                              |

**Inti alasannya:** data ini pada dasarnya **linear dan berurutan**. Model sederhana yang sesuai dengan sifat data (Ordinal Logit) sudah setara dengan boosting. Menambahkan CatBoost memberi sedikit kenaikan, dan hasilnya tetap mudah dijelaskan ke juri maupun pemda.

## 5. Temuan utama untuk presentasi

- Fitur paling berpengaruh: **literasi digital**, lalu **kualitas internet, rating, metode pembayaran digital, pelatihan, frekuensi posting, ulasan, dan akses kredit**.
- Faktor yang bisa diintervensi (literasi, pelatihan, pembayaran digital) lebih penting daripada profil pemilik (usia, modal).
- 57% UMKM yang masih "Tunai saja" berstatus Menurun.
- Keunggulan Bandar Lampung dan Metro sebagian besar dijelaskan oleh internet dan literasi yang lebih baik, bukan karena lokasinya.
- Rekomendasi: pakai **P(Menurun)** sebagai skor prioritas pendampingan.

## 6. Berkas

| Berkas              | Isi                                                                      |
| ------------------- | ------------------------------------------------------------------------ |
| `solusi.ipynb`      | notebook utama (berjalan di lokal, Kaggle, dan Colab)                    |
| `solusi_xai.ipynb`  | salinan + XAI tambahan (SHAP per UMKM, dependence plot); _segera dibuat_ |
| `Asap Karhutla.csv` | submission 1.400 baris                                                   |
| `figures/`          | grafik PNG untuk PPT                                                     |
