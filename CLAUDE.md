# Lomba GEMATIK VI — Prediksi Status Pertumbuhan UMKM (deadline 16.00 WIB)

- Data asli di `konteks/` (read-only). Target `Status_Pertumbuhan` (Menurun/Stabil/Tumbuh), metrik **Macro F1**.
- Split WAJIB pada df mentah tanpa sort/filter: `train_test_split(df, test_size=0.2, stratify=df[TARGET], random_state=42)`.
- `holdout` HANYA untuk evaluasi akhir sekali + submission. Tidak boleh fit/tuning/pilih fitur di holdout.
- Semua preprocessing yang "belajar" (imputasi, encoding, scaling) harus di dalam sklearn `Pipeline` (anti-leakage di CV).
- Validasi: 5-fold StratifiedKFold di train, seed 42.
- Dua versi, masing-masing di subfolder `A/` dan `B/` dari: `figs/`, `hasil/`, `solusi/`, `workflow/`, `ppt/`.
  - **A** = solusi Claude (`solusi/A/solusi.py` → jupytext → `solusi.ipynb`; jalankan dari `solusi/A/`), holdout 0,655.
  - **B** = `solusi/B/final-asap-karhutla.ipynb` (Ordinal Logit + CatBoost), holdout 0,666 — **versi yang dikumpulkan**.
- Submission: `hasil/<A|B>/Asap Karhutla.csv` (ID, Status_Pertumbuhan; urut sample_submission).
- Penjelasan presentasi: `workflow/<A|B>/WORKFLOW.md`; log eksperimen A: `workflow/A/EXPERIMENTS.md`.
- Canva: link lama = versi A, https://www.canva.com/d/zWvlcPGS-P3yAIu = versi B.
