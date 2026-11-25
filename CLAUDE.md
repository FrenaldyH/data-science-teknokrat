# Lomba GEMATIK VI — Prediksi Status Pertumbuhan UMKM (deadline 16.00 WIB)

- Data asli di `konteks/` (read-only). Target `Status_Pertumbuhan` (Menurun/Stabil/Tumbuh), metrik **Macro F1**.
- Split WAJIB pada df mentah tanpa sort/filter: `train_test_split(df, test_size=0.2, stratify=df[TARGET], random_state=42)`.
- `holdout` HANYA untuk evaluasi akhir sekali + submission. Tidak boleh fit/tuning/pilih fitur di holdout.
- Semua preprocessing yang "belajar" (imputasi, encoding, scaling) harus di dalam sklearn `Pipeline` (anti-leakage di CV).
- Validasi: 5-fold StratifiedKFold di train, seed 42.
- Sumber kode: `solusi.py` (format percent) → `jupytext --to ipynb` → `jupyter nbconvert --execute --inplace solusi.ipynb`.
- Output: grafik ke `figs/`, skor ke `hasil/metrics.json`, submission `hasil/<NamaTim>.csv` (ID, Status_Pertumbuhan; urut sample_submission).
- Catat tiap eksperimen di `EXPERIMENTS.md`; penjelasan untuk presentasi di `WORKFLOW.md` (Bahasa Indonesia).
