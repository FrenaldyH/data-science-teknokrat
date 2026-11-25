# Log Eksperimen — Macro F1 (5-fold Stratified CV di train, seed 42)

| # | Eksperimen | Alasan | CV Macro F1 | Keputusan |
|---|---|---|---|---|
| 1 | Dummy (selalu "Stabil") | Batas bawah | 0,200 | Pembanding |
| 2 | Logistic Regression (balanced) | Baseline linear, mudah dijelaskan | 0,649 ± 0,014 | Masuk ensemble |
| 3 | Random Forest (balanced, 400 pohon) | Ensemble pohon, tahan outlier | 0,647 ± 0,011 | Masuk ensemble |
| 4 | LightGBM default | Biasanya terkuat di data tabular | 0,646 ± 0,005 | — |
| 5 | LightGBM balanced | Macro F1 menilai semua kelas setara | 0,644 ± 0,007 | — |
| 6 | LightGBM balanced **tanpa** fitur rasio | Uji apakah feature engineering membantu | 0,650 ± 0,007 | Rasio **tidak** membantu signifikan |
| 7 | LightGBM tuned (RandomizedSearch 25 kombinasi) | Cari hyperparameter terbaik | 0,656 ± 0,008 | Masuk ensemble |
| 8 | Ensemble soft-voting LR + LightGBM | Gabungkan model linear & pohon | 0,659 ± 0,008 | — |
| 9 | **Ensemble soft-voting LR + RF + LightGBM** | Tambah keragaman model | **0,665 ± 0,007** | **Model final** |
| 10 | + bobot probabilitas kelas (grid 0,7–1,5) | Optimasi Macro F1 di prediksi out-of-fold | OOF 0,671 | Optimum di tepi grid (0,7) → grid diperluas |
| 11 | + bobot kelas (grid 0,5–1,5) → Menurun ×0,65 | Koreksi: balancing membuat Menurun terlalu sering ditebak | **OOF 0,671** | **Dipakai** |

**Evaluasi akhir holdout (sekali, model final #11): Macro F1 = 0,655**
(Menurun F1 0,624 · Stabil 0,625 · Tumbuh 0,715).

Catatan kejujuran: skor holdout juga sempat tercetak pada versi #7 (0,640) dan #9 (0,651) karena notebook dijalankan ulang,
tetapi **semua keputusan** (pilih ensemble, pilih bobot) diambil dari skor CV/OOF di train, bukan dari holdout.
