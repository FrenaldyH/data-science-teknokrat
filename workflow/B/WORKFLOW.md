# WORKFLOW versi B: final-asap-karhutla.ipynb (VERSI YANG DIKUMPULKAN)

> Baca ini sebelum presentasi (±10 menit). Isinya alur, alasan tiap keputusan, isi per slide, dan prediksi pertanyaan juri.
> Kode: `solusi/B/final-asap-karhutla.ipynb` · CSV: `hasil/B/Asap Karhutla.csv` · PPT: `ppt/B/` ·
> Canva versi B: https://www.canva.com/d/zWvlcPGS-P3yAIu (link lama Canva = versi A)

## Hasil utama (hafalkan)
- **Macro F1 holdout = 0,666** (OOF CV 0,673 seed 42; rata-rata 3 seed fold 0,672).
- Model final: **soft-voting Ordinal Logit (0,5) + CatBoost tuned (0,5)**, prediksi = kelas berprobabilitas tertinggi.
- Faktor terkuat: **literasi digital** (koefisien +1,35), lalu kualitas internet (+0,74), rating (+0,49), pelatihan (+0,36).
- Untuk pemda: dari **20% UMKM berisiko tertinggi, 75% memang Menurun** (rata-rata hanya 27%).
- Notebook sudah dijalankan ulang di laptop lokal → hasil **identik** dengan Kaggle (reproducible).

## Alur kerja & alasan
1. **Split protokol paling awal** (`test_size=0.2, stratify, random_state=42`) di data mentah. Dicek: 1.400 ID holdout sama
   persis (urutannya juga) dengan `sample_submission`.
2. **Audit kualitas hanya di train:**
   - Nilai kosong di 8 kolom (0,4–8%). Proporsi target saat kolom kosong ≈ proporsi umum → *missing at random* → aman
     diimputasi, tidak perlu buang baris (membuang baris = kehilangan ±25% data).
   - `Kabupaten_Kota` 30 variasi → 15 (huruf kapital tidak konsisten).
   - Omzet, followers, modal sangat miring (skewness omzet 16), tetapi masih masuk akal → tidak dibuang, di-`log1p`.
   - Tidak ada duplikat, tidak ada nilai di luar rentang logis.
3. **EDA:** hampir semua fitur bergerak **monoton** Menurun → Stabil → Tumbuh (literasi 39 → 53 → 67). Ini petunjuk target
   bersifat **ordinal** → alasan membuat Ordinal Logit.
4. **Feature engineering:** encode ordinal (pendidikan, internet, pembayaran, Ya/Tidak), `log1p` 6 kolom, one-hot kab/kota &
   sektor. Fitur rasio diuji: 0,664 vs 0,666 → **tidak dipakai** (lebih sederhana lebih baik).
5. **Pipeline:** model linear → IterativeImputer + penanda kosong + StandardScaler; model pohon → NaN & kategori ditangani
   native. Semua statistik dihitung hanya dari fold latih.
6. **7 model, fold yang sama (OOF Macro F1):** LogReg 0,667 · XGBoost 0,665 · Ordinal Logit 0,665 · CatBoost 0,664 ·
   Random Forest 0,661 · LightGBM 0,658 · HistGB 0,640. Linear ≈ boosting → pola sebagian besar linear.
7. **Tuning:** Ordinal Logit `alpha` (stabil di semua nilai, dipakai 10); CatBoost via Optuna → 0,667.
8. **Ensemble:** grid bobot di OOF; terbaik 0,673 (0,4/0,2/0,4) tetapi dipilih **0,5/0,5 yang sederhana** agar tidak overfit
   ke fold tertentu. **Validasi ulang seed 7 & 2024** → rata-rata ensemble 0,672 > model tunggal terbaik (CatBoost 0,669).
9. **Evaluasi sekali di holdout:** Macro F1 0,666; F1 Menurun 0,65 · Stabil 0,65 · Tumbuh 0,70.
10. **Analisis kesalahan:** 470 salah dari 1.400; hanya **7** yang Menurun ↔ Tumbuh (sisanya bertetangga dengan Stabil).
    Keyakinan > 0,8 → akurasi 91%. 41% UMKM Menurun terbaca Stabil (titik lemah).
11. **Interpretasi:** koefisien Ordinal Logit (arah +/−) dan SHAP CatBoost (sepakat literasi digital terkuat).
12. **Submission:** urut sesuai `sample_submission`, validasi format (1.400 baris, 2 kolom, tanpa duplikat, label valid).

## Yang dicoba tetapi tidak dipakai (bagus untuk diceritakan)
| Percobaan | Hasil | Alasan tidak dipakai |
|---|---|---|
| `class_weight="balanced"` | 0,647 (turun) | Model jadi terlalu sering menebak Menurun; kelas tidak terlalu timpang (27/43/30) |
| Optimasi bobot/ambang per kelas | +0,0005 | Masih dalam noise, tidak sebanding risiko overfit |
| Fitur rasio/interaksi | 0,664 vs 0,666 | Tidak menaikkan skor |
| Imputasi median vs iteratif | selisih ≤ 0,002 | Pengaruh kecil |

## Isi per slide (naskah lengkap ada di speaker notes Canva)
1. **Judul**: Macro F1 holdout 0,666.
2. **Daftar isi**.
3. **Pemahaman masalah**: 7.000 UMKM, 3 kelas (43/30/27%), Macro F1, split 80:20.
4. **Kualitas data**: 30 → 15 kab/kota, kosong ≤ 8%, omzet ekstrem, verifikasi ID holdout.
5. **EDA**: literasi 39 → 53 → 67; fitur bergerak monoton → target ordinal.
6. **Pra-proses**: IterativeImputer / NaN native, log1p 6 kolom, encoding, rasio tidak dipakai.
7. **Pemodelan**: LR 0,667 · Ordinal 0,665 · XGB 0,665 · CatBoost tuned 0,667 · **Ensemble 0,673** (3 seed 0,672).
8. **Evaluasi**: holdout 0,666, confusion matrix, hanya 7 salah jauh, 41% Menurun → Stabil.
9. **Fitur berpengaruh**: pendorong (literasi +1,35, internet +0,74, rating +0,49, pelatihan +0,36) vs penghambat
   (sektor eceran −0,39, modal awal −0,21, kerajinan −0,18, jarak −0,08).
10. **Rekomendasi**: skor P(Menurun) → 20% teratas, 75% tepat; pelatihan literasi digital, pelatihan & QRIS, internet daerah.
11. **Kesimpulan**. 12. **Tim**. 13. **Terima kasih**.

## Prediksi pertanyaan juri + jawaban
1. **Bagaimana mencegah kebocoran data?** Split pertama sesuai protokol; imputasi/scaling di dalam Pipeline per fold;
   tuning, bobot ensemble, dan pemilihan model hanya dari OOF train; holdout dipakai sekali.
2. **Kenapa tidak pakai Ordinal Logit saja? Di holdout dia 0,671, lebih tinggi dari ensemble.** Model dipilih dari CV, bukan
   holdout. Di CV (3 seed) ensemble 0,672 vs Ordinal 0,665. Memilih berdasarkan holdout = memakai data uji untuk
   keputusan (melanggar aturan) dan selisih 0,005 di 1.400 baris masih dalam noise.
3. **Apa itu Ordinal Logit?** Satu skor laten pertumbuhan z = x·β dan dua ambang θ₁ < θ₂: di bawah θ₁ Menurun, di antara
   Stabil, di atas θ₂ Tumbuh. Satu koefisien per fitur → lebih sedikit parameter, lebih stabil, dan mudah dijelaskan.
4. **Kenapa ensemble dengan CatBoost?** Ordinal menangkap tren linear global, CatBoost menangkap non-linear/interaksi;
   kesalahannya tidak identik sehingga rata-rata probabilitas mengurangi varians.
5. **Kenapa bobot 0,5/0,5, bukan bobot terbaik grid?** Bobot terbaik grid bisa kebetulan cocok dengan fold seed 42.
   Bobot sederhana lalu divalidasi di seed 7 & 2024, tetap unggul.
6. **Mana proses tuning Optuna-nya?** Parameter diambil dari run Optuna sebelumnya (`RUN_OPTUNA=False` agar notebook
   cepat). Set `RUN_OPTUNA=True` untuk mengulang 25 trial.
7. **Kenapa tidak class balancing?** Sudah dicoba: turun ke 0,647 karena terlalu banyak menebak Menurun.
8. **Apakah overfit?** CV 0,672 vs holdout 0,666: selisih kecil, di bawah simpangan antar fold (±0,01).
9. **Bagaimana pemda memakai model?** Hitung P(Menurun) tiap UMKM → urutkan → dampingi 20% teratas (75% tepat sasaran,
   ±3× lebih baik dari acak). Profil berisiko: literasi rendah (median 37 vs 53), internet rendah 58%, tunai 39%,
   belum pelatihan 76%.
10. **Kenapa skor mentok ±0,67?** Semua tipe model (linear, boosting) mentok di kisaran sama → kemungkinan batas
    informasi/noise data sintetis; kelas Stabil tumpang tindih dengan dua kelas lain (dugaan, bukan bukti pasti).
