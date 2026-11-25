# %% [markdown]
# # Prediksi Status Pertumbuhan UMKM Digital — Provinsi Lampung
# **Lomba Data Science GEMATIK VI — Babak Final**
#
# **Tugas:** klasifikasi 3 kelas `Status_Pertumbuhan` (Menurun / Stabil / Tumbuh). **Metrik:** Macro F1.
#
# **Alur notebook:**
# 1. Load data & split sesuai protokol wajib
# 2. Pemahaman data (EDA) — hanya pada `train`
# 3. Cleaning (penulisan tidak konsisten) & feature engineering
# 4. Preprocessing di dalam `Pipeline` (anti-leakage)
# 5. Perbandingan model dengan 5-fold Stratified CV
# 6. Tuning LightGBM
# 7. Evaluasi akhir SEKALI di `holdout` + submission
# 8. Interpretasi: fitur paling berpengaruh

# %%
# Imports and global settings
import json
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from lightgbm import LGBMClassifier
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, f1_score
from sklearn.model_selection import (RandomizedSearchCV, StratifiedKFold,
                                     cross_val_predict, cross_val_score,
                                     train_test_split)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (FunctionTransformer, OneHotEncoder,
                                   OrdinalEncoder, StandardScaler)

warnings.filterwarnings("ignore")
SEED = 42
TEAM = "Asap Karhutla"  # submission file name: <TEAM>.csv
DATA, FIGS, HASIL = Path("../../konteks"), Path("../../figs/A"), Path("../../hasil/A")  # run from solusi/A/
FIGS.mkdir(exist_ok=True)
HASIL.mkdir(exist_ok=True)
TARGET = "Status_Pertumbuhan"
CLASSES = ["Menurun", "Stabil", "Tumbuh"]
PALETTE = {"Menurun": "#d1495b", "Stabil": "#8d99ae", "Tumbuh": "#2a9d8f"}
sns.set_theme(style="whitegrid", context="notebook")


def savefig(name):
    """Save current figure to figs/ (used in the PPT) and show it."""
    plt.tight_layout()
    plt.savefig(FIGS / f"{name}.png", dpi=150, bbox_inches="tight")
    plt.show()

# %% [markdown]
# ## 1. Load data & split sesuai protokol (WAJIB)
# Split dilakukan **paling awal, pada data mentah**, persis sesuai protokol panitia.
# Kenapa? `random_state=42` memilih baris holdout berdasarkan **urutan baris** — kalau data diurutkan/dibuang barisnya
# sebelum split, isi holdout berubah dan ID submission tidak cocok. `assert` di bawah membuktikan ID holdout kita
# **identik** dengan `sample_submission.csv`.

# %%
# Mandatory split protocol: on the raw dataframe, no sorting/shuffling beforehand
df = pd.read_csv(DATA / "data_mentah.csv")
train, holdout = train_test_split(df, test_size=0.2, stratify=df[TARGET], random_state=42)
sample = pd.read_csv(DATA / "sample_submission.csv")

# Proof that our split matches the organizer's holdout exactly
assert set(holdout["ID"]) == set(sample["ID"]) and len(holdout) == len(sample) == 1400
print(f"Total: {len(df)} | train: {len(train)} | holdout: {len(holdout)}  -> ID holdout cocok dengan sample_submission ✔")
print(pd.concat([train[TARGET].value_counts(normalize=True).rename("train"),
                 holdout[TARGET].value_counts(normalize=True).rename("holdout")], axis=1).round(3))

# %% [markdown]
# ## 2. Pemahaman data (EDA) — hanya pada `train`
# Holdout tidak dilihat sama sekali di tahap ini, agar pilihan fitur/preprocessing tidak "mengintip" data uji.

# %%
# Basic structure and missing values (train only)
print(train.shape)
train.info()
missing = train.isna().mean().sort_values(ascending=False)
missing = missing[missing > 0] * 100
print("\nPersentase missing per kolom (train):\n", missing.round(1))

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
train[TARGET].value_counts().reindex(CLASSES).plot.bar(ax=axes[0], color=[PALETTE[c] for c in CLASSES])
axes[0].set_title("Distribusi target (train)")
axes[0].set_xlabel("")
axes[0].tick_params(axis="x", rotation=0)
missing.sort_values().plot.barh(ax=axes[1], color="#577590")
axes[1].set_title("Persentase nilai kosong per kolom (train)")
axes[1].set_xlabel("% missing")
savefig("01_target_dan_missing")

# %% [markdown]
# ### Temuan kualitas data
# - **Penulisan tidak konsisten:** `Kabupaten_Kota` punya ±30 variasi untuk 15 kab/kota (mis. `BANDAR LAMPUNG` vs `Bandar Lampung`).
# - **Nilai kosong** di 8 kolom (Rating, Skor Literasi, Modal, Omzet, dll).
# - **Nilai ekstrem**: Omzet & Followers sangat miring ke kanan (lihat statistik di bawah).

# %%
# Inconsistent spelling and extreme values
print("Variasi Kabupaten_Kota (raw):", train["Kabupaten_Kota"].nunique())
print(train["Kabupaten_Kota"].value_counts().tail(8))
num_raw = train.select_dtypes("number").columns
print(train[num_raw].describe(percentiles=[0.5, 0.99]).T.round(2))

# %%
# How numeric features differ between classes (median per class) — quick signal check
print(train.groupby(TARGET)[list(num_raw)].median().T.round(2))

# %% [markdown]
# **Interpretasi median per kelas:** pola paling jelas ada pada **Skor Literasi Digital** (Menurun ±39 → Stabil ±53 →
# Tumbuh ±67), disusul frekuensi posting, followers, jumlah ulasan, dan omzet yang naik bertahap dari Menurun ke Tumbuh.
# Sebaliknya **jarak ke pusat kota** turun (UMKM yang tumbuh cenderung lebih dekat kota). Usia & lama usaha hampir sama
# di ketiga kelas → kemungkinan kurang informatif.

# %%
# Boxplots of the most informative-looking numeric features per class (log scale for skewed ones)
key_num = ["Skor_Literasi_Digital", "Platform_Digital_Aktif", "Frekuensi_Posting_Per_Minggu",
           "Followers_Media_Sosial", "Rating_Rata_Rata", "Jumlah_Ulasan",
           "Omzet_Bulanan_Juta", "Lama_Usaha_Bulan", "Modal_Awal_Juta"]
fig, axes = plt.subplots(3, 3, figsize=(14, 11))
for ax, col in zip(axes.ravel(), key_num):
    sns.boxplot(data=train, x=TARGET, y=col, order=CLASSES, palette=PALETTE, ax=ax, showfliers=False)
    ax.set_title(col)
    ax.set_xlabel("")
    ax.set_ylabel("")
plt.suptitle("Fitur numerik per status pertumbuhan (train, tanpa outlier)", y=1.01)
savefig("02_boxplot_per_kelas")

# %%
# Share of each class within key categorical features
cat_show = ["Pernah_Pelatihan", "Metode_Pembayaran_Digital", "Kualitas_Internet", "Akses_Kredit"]
fig, axes = plt.subplots(1, 4, figsize=(18, 4))
for ax, col in zip(axes, cat_show):
    ct = pd.crosstab(train[col], train[TARGET], normalize="index")[CLASSES]
    ct.plot.bar(stacked=True, ax=ax, color=[PALETTE[c] for c in CLASSES], legend=False)
    ax.set_title(col)
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=0)
axes[-1].legend(CLASSES, bbox_to_anchor=(1, 1))
plt.suptitle("Proporsi status pertumbuhan per kategori (train)", y=1.03)
savefig("03_kategori_vs_target")

# %%
# Correlation between numeric features (train)
plt.figure(figsize=(10, 8))
sns.heatmap(train[num_raw].corr(), cmap="RdBu_r", center=0, annot=True, fmt=".1f", annot_kws={"size": 7})
plt.title("Korelasi antar fitur numerik (train)")
savefig("04_korelasi")

# %% [markdown]
# ## 3. Cleaning & feature engineering (stateless)
# Langkah di sini adalah **aturan tetap** (tidak "belajar" dari data), sehingga aman diterapkan sama ke train & holdout:
# - **Normalisasi teks** `Kabupaten_Kota` → huruf kapital tiap kata, sehingga 30 variasi kembali menjadi 15 kategori.
# - **Fitur rasio bermakna bisnis:** omzet per modal (produktivitas modal), ulasan per bulan usaha (laju pelanggan),
#   followers per platform, omzet per karyawan. Fitur ini dipertahankan **hanya jika skor CV naik** (diuji di bagian 5).

# %%
def clean(d):
    """Fix inconsistent spelling of categorical text (fixed rule, no learning)."""
    d = d.copy()
    for col in d.select_dtypes("object").columns:
        d[col] = d[col].str.strip()
    d["Kabupaten_Kota"] = d["Kabupaten_Kota"].str.title()
    return d


def add_features(d):
    """Add business-meaningful ratio features (row-wise, no learning)."""
    d = d.copy()
    d["Omzet_per_Modal"] = d["Omzet_Bulanan_Juta"] / d["Modal_Awal_Juta"]
    d["Ulasan_per_Bulan"] = d["Jumlah_Ulasan"] / d["Lama_Usaha_Bulan"]
    d["Followers_per_Platform"] = d["Followers_Media_Sosial"] / (d["Platform_Digital_Aktif"] + 1)
    d["Omzet_per_Karyawan"] = d["Omzet_Bulanan_Juta"] / (d["Jumlah_Karyawan"] + 1)
    return d


X_train = add_features(clean(train.drop(columns=[TARGET])))
y_train = train[TARGET]
X_hold = add_features(clean(holdout.drop(columns=[TARGET])))
y_hold = holdout[TARGET]

assert X_train["Kabupaten_Kota"].nunique() == 15
print("Kabupaten_Kota setelah cleaning:", X_train["Kabupaten_Kota"].nunique(), "kategori")

# %% [markdown]
# ## 4. Preprocessing di dalam `Pipeline` (anti-leakage)
# | Kelompok | Perlakuan | Alasan |
# |---|---|---|
# | Numerik biasa | imputasi median + penanda "tadinya kosong" + standarisasi | kosongnya data bisa informatif; skala setara untuk Logistic Regression |
# | Numerik miring (omzet, followers, modal, ulasan, rasio) | `log1p` → imputasi median + penanda | meredam nilai ekstrem tanpa membuang baris |
# | Ordinal (Pendidikan, Internet, Metode bayar) | encoding berurutan | urutannya bermakna (SD/SMP < SMA < Diploma < Sarjana) |
# | Nominal (Kabupaten, Sektor) & biner (Ya/Tidak) | one-hot | tanpa urutan, agar model tidak menganggap "Kuliner > Fashion" |
#
# Semua langkah ini berada **di dalam `Pipeline`**, sehingga saat cross-validation median/kategori dihitung **hanya dari
# fold latih** — fold validasi tidak bocor ke preprocessing.

# %%
NUM_PLAIN = ["Usia_Pemilik", "Lama_Usaha_Bulan", "Jumlah_Karyawan", "Skor_Literasi_Digital",
             "Platform_Digital_Aktif", "Frekuensi_Posting_Per_Minggu", "Jarak_ke_Pusat_Kota_km", "Rating_Rata_Rata"]
NUM_SKEW = ["Modal_Awal_Juta", "Followers_Media_Sosial", "Jumlah_Ulasan", "Omzet_Bulanan_Juta"]
FE_COLS = ["Omzet_per_Modal", "Ulasan_per_Bulan", "Followers_per_Platform", "Omzet_per_Karyawan"]
ORD = {"Pendidikan_Pemilik": ["SD/SMP", "SMA", "Diploma", "Sarjana"],
       "Kualitas_Internet": ["Rendah", "Sedang", "Tinggi"],
       "Metode_Pembayaran_Digital": ["Tunai saja", "QRIS", "Multi-kanal"]}
NOMINAL = ["Kabupaten_Kota", "Sektor_Usaha", "Pernah_Pelatihan", "Akses_Kredit"]


def make_preprocessor(use_fe=True):
    """Build the ColumnTransformer; every learned statistic is fit inside CV folds only."""
    skew = NUM_SKEW + (FE_COLS if use_fe else [])
    num_pipe = Pipeline([("impute", SimpleImputer(strategy="median", add_indicator=True)),
                         ("scale", StandardScaler())])
    skew_pipe = Pipeline([("log", FunctionTransformer(np.log1p, feature_names_out="one-to-one")),
                          ("impute", SimpleImputer(strategy="median", add_indicator=True)),
                          ("scale", StandardScaler())])
    ord_pipe = Pipeline([("encode", OrdinalEncoder(categories=list(ORD.values()),
                                                   handle_unknown="use_encoded_value", unknown_value=np.nan)),
                         ("impute", SimpleImputer(strategy="most_frequent", add_indicator=True))])
    nom_pipe = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                         ("onehot", OneHotEncoder(handle_unknown="ignore", drop="if_binary"))])
    return ColumnTransformer([("num", num_pipe, NUM_PLAIN), ("skew", skew_pipe, skew),
                              ("ord", ord_pipe, list(ORD)), ("nom", nom_pipe, NOMINAL)])


def make_pipe(model, use_fe=True):
    """Preprocessing + model in one Pipeline."""
    return Pipeline([("prep", make_preprocessor(use_fe)), ("model", model)])


print("Contoh hasil preprocessing (fit di train):", make_preprocessor().fit_transform(X_train).shape)

# %% [markdown]
# ## 5. Perbandingan model — 5-fold Stratified Cross-Validation (di train)
# - **Kenapa CV, bukan satu split validasi?** 5 kali uji memberi rata-rata ± simpangan yang jauh lebih stabil.
# - **Dummy** = batas bawah (selalu menebak kelas terbanyak). Model yang baik harus jauh di atasnya.
# - **`class_weight="balanced"`**: Macro F1 memberi bobot **sama** untuk tiap kelas, jadi kelas kecil (Menurun) sama
#   pentingnya dengan kelas besar (Stabil). Balancing membuat model tidak mengabaikan kelas kecil.

# %%
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)


def lgbm(**kw):
    """LightGBM with sensible defaults."""
    params = dict(n_estimators=400, learning_rate=0.05, num_leaves=31, subsample=0.85, subsample_freq=1,
                  colsample_bytree=0.8, random_state=SEED, verbose=-1, n_jobs=4)
    params.update(kw)
    return LGBMClassifier(**params)


candidates = {
    "Dummy (kelas terbanyak)": (DummyClassifier(strategy="most_frequent"), True),
    "Logistic Regression": (LogisticRegression(max_iter=3000, class_weight="balanced"), True),
    "Random Forest": (RandomForestClassifier(n_estimators=400, min_samples_leaf=2, class_weight="balanced",
                                             n_jobs=-1, random_state=SEED), True),
    "LightGBM (tanpa balancing)": (lgbm(), True),
    "LightGBM (balanced)": (lgbm(class_weight="balanced"), True),
    "LightGBM (balanced, tanpa fitur rasio)": (lgbm(class_weight="balanced"), False),
}

cv_results, pipes = {}, {}


def evaluate(name, pipe):
    """Score a pipeline with 5-fold CV on train and remember it."""
    scores = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="f1_macro", n_jobs=5)
    cv_results[name] = {"mean": scores.mean(), "std": scores.std()}
    pipes[name] = pipe
    print(f"{name:42s} Macro F1 CV = {scores.mean():.4f} ± {scores.std():.4f}")


for name, (model, use_fe) in candidates.items():
    evaluate(name, make_pipe(model, use_fe))

# %% [markdown]
# ## 6. Tuning LightGBM (RandomizedSearchCV, tetap di dalam train)
# Mencoba kombinasi hyperparameter acak dan memilih yang skor Macro F1 CV-nya tertinggi. Holdout tidak dipakai.

# %%
search = RandomizedSearchCV(
    make_pipe(lgbm(class_weight="balanced", n_jobs=1), use_fe=True),
    param_distributions={
        "model__n_estimators": [200, 300, 500, 800],
        "model__learning_rate": [0.01, 0.02, 0.03, 0.05, 0.1],
        "model__num_leaves": [7, 15, 31, 63],
        "model__min_child_samples": [10, 20, 40, 80],
        "model__subsample": [0.7, 0.85, 1.0],
        "model__colsample_bytree": [0.5, 0.7, 0.9],
        "model__reg_lambda": [0, 1, 5, 10],
    },
    n_iter=25, scoring="f1_macro", cv=cv, random_state=SEED, n_jobs=-1)
search.fit(X_train, y_train)
print(f"Best CV Macro F1 (search): {search.best_score_:.4f}")
print("Best params:", search.best_params_)
best_lgbm = clone(search.best_estimator_)
evaluate("LightGBM (tuned)", best_lgbm)

# %% [markdown]
# ## 6b. Ensemble soft-voting
# Logistic Regression (linear), Random Forest, dan LightGBM "berpikir" dengan cara berbeda. Rata-rata probabilitas
# ketiganya (soft voting) membuat kesalahan satu model bisa ditutup model lain.

# %%
lr_pipe, rf_pipe = pipes["Logistic Regression"], pipes["Random Forest"]
evaluate("Ensemble LR + LightGBM",
         VotingClassifier([("lr", lr_pipe), ("lgbm", best_lgbm)], voting="soft"))
evaluate("Ensemble LR + RF + LightGBM",
         VotingClassifier([("lr", lr_pipe), ("rf", rf_pipe), ("lgbm", best_lgbm)], voting="soft"))

# %%
# Model comparison chart (all candidates)
res = pd.DataFrame(cv_results).T.sort_values("mean")
plt.figure(figsize=(9, 5.5))
colors = ["#2a9d8f" if n == res.index[-1] else "#8d99ae" for n in res.index]
plt.barh(res.index, res["mean"], xerr=res["std"], color=colors)
for i, v in enumerate(res["mean"]):
    plt.text(v + 0.01, i, f"{v:.3f}", va="center")
plt.xlabel("Macro F1 (5-fold CV, train)")
plt.title("Perbandingan model (semua kandidat)")
plt.xlim(0, 1)
savefig("05_perbandingan_model")

# %% [markdown]
# ### Memilih model final + penyesuaian bobot kelas
# - Model final = **Macro F1 CV tertinggi** (keputusan 100% dari train).
# - **Bobot kelas:** Macro F1 menghukum kelas yang kurang terprediksi. Kita kalikan probabilitas tiap kelas dengan bobot
#   (0,5–1,5) dan pilih bobot yang memaksimalkan Macro F1 pada **prediksi out-of-fold di train** (tiap baris
#   diprediksi oleh model yang tidak melihat baris itu). Holdout tetap tidak tersentuh.

# %%
# Pick the final model purely from CV scores on train
final_name = max(cv_results, key=lambda n: cv_results[n]["mean"])
final_pipe = clone(pipes[final_name])
print("Model final:", final_name, f"(CV {cv_results[final_name]['mean']:.4f})")

# Out-of-fold probabilities on train (each row predicted by a model that never saw it)
oof_proba = cross_val_predict(final_pipe, X_train, y_train, cv=cv, n_jobs=5, method="predict_proba")
labels = np.array(sorted(CLASSES))  # sklearn orders classes alphabetically


def predict_weighted(proba, w):
    """Argmax of class probabilities multiplied by per-class weights."""
    return labels[np.argmax(proba * w, axis=1)]


# Grid-search weights for Menurun & Tumbuh (Stabil fixed at 1) on OOF predictions
grid = np.round(np.arange(0.5, 1.51, 0.05), 2)
base_f1 = f1_score(y_train, predict_weighted(oof_proba, np.ones(3)), average="macro")
best_w, best_f1 = np.ones(3), base_f1
for wm in grid:
    for wt in grid:
        w = np.array([wm, 1.0, wt])
        s = f1_score(y_train, predict_weighted(oof_proba, w), average="macro")
        if s > best_f1 + 1e-4:
            best_w, best_f1 = w, s
# Only keep the adjustment if it clearly helps (avoid fitting noise)
if best_f1 - base_f1 < 0.003:
    best_w, best_f1 = np.ones(3), base_f1
weights = {str(k): float(v) for k, v in zip(labels, best_w)}
print(f"OOF Macro F1 tanpa bobot: {base_f1:.4f} | dengan bobot {weights}: {best_f1:.4f}")

# Out-of-fold error analysis on train
oof = predict_weighted(oof_proba, best_w)
print(classification_report(y_train, oof, digits=3))

# %% [markdown]
# ## 7. Evaluasi akhir — SEKALI di holdout + submission
# Model final dilatih ulang pada **seluruh train**, lalu memprediksi holdout **satu kali**.
# Holdout tidak dipakai untuk memilih model/fitur/parameter — sesuai aturan lomba.

# %%
final_pipe.fit(X_train, y_train)
pred_hold = predict_weighted(final_pipe.predict_proba(X_hold), best_w)
holdout_f1 = f1_score(y_hold, pred_hold, average="macro")
print(f"Macro F1 HOLDOUT ({final_name}): {holdout_f1:.4f}\n")
print(classification_report(y_hold, pred_hold, digits=3))

fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
ConfusionMatrixDisplay.from_predictions(y_hold, pred_hold, labels=CLASSES, cmap="Blues", ax=axes[0], colorbar=False)
axes[0].set_title("Confusion matrix holdout (jumlah)")
ConfusionMatrixDisplay.from_predictions(y_hold, pred_hold, labels=CLASSES, normalize="true", values_format=".2f",
                                        cmap="Blues", ax=axes[1], colorbar=False)
axes[1].set_title("Confusion matrix holdout (proporsi per kelas asli)")
for ax in axes:
    ax.grid(False)  # seaborn grid lines would cross the matrix cells
savefig("06_confusion_matrix")

# %%
# Build submission in sample_submission order and validate the format
sub = (pd.DataFrame({"ID": holdout["ID"].values, TARGET: pred_hold})
       .set_index("ID").loc[sample["ID"]].reset_index())
assert list(sub.columns) == ["ID", TARGET]
assert len(sub) == 1400 and sub["ID"].is_unique and set(sub[TARGET]) <= set(CLASSES)
sub_path = HASIL / f"{TEAM}.csv"
sub.to_csv(sub_path, index=False)
print("Submission tersimpan:", sub_path)
print(sub[TARGET].value_counts())

# %% [markdown]
# ## 8. Interpretasi — fitur paling berpengaruh
# Kontribusi fitur diambil dari model final yang dilatih di train (bukan dari holdout).

# %%
# For an ensemble, explain its LightGBM member (the strongest single model)
explain_pipe = final_pipe.named_estimators_["lgbm"] if isinstance(final_pipe, VotingClassifier) else final_pipe
feat_names = explain_pipe.named_steps["prep"].get_feature_names_out()
model = explain_pipe.named_steps["model"]
if hasattr(model, "booster_"):  # LightGBM: total gain = how much each feature reduces loss
    imp = model.booster_.feature_importance(importance_type="gain")
elif hasattr(model, "feature_importances_"):
    imp = model.feature_importances_
else:  # linear model: mean absolute coefficient
    imp = np.abs(model.coef_).mean(axis=0)
imp = pd.Series(imp, index=[f.split("__", 1)[1] for f in feat_names])
imp = (imp / imp.sum()).sort_values(ascending=False)
print(imp.head(15).round(4))

plt.figure(figsize=(9, 6))
imp.head(15).sort_values().plot.barh(color="#2a9d8f")
plt.title("15 fitur paling berpengaruh (komponen LightGBM, gain)")
plt.xlabel("Kontribusi relatif")
savefig("07_feature_importance")

# %%
# Save all metrics for the report / PPT
metrics = {"cv": cv_results, "final_model": final_name, "holdout_macro_f1": holdout_f1,
           "best_params": search.best_params_, "class_weights": weights,
           "oof_f1_unweighted": base_f1, "oof_f1_weighted": best_f1,
           "holdout_report": classification_report(y_hold, pred_hold, output_dict=True),
           "top_features": imp.head(15).round(4).to_dict()}
(HASIL / "metrics.json").write_text(json.dumps(metrics, indent=2, default=float))
print(json.dumps({k: metrics[k] for k in ["final_model", "holdout_macro_f1"]}, indent=2, default=float))

# %% [markdown]
# ## Kesimpulan
# Lihat ringkasan skor di atas dan `WORKFLOW.md` untuk interpretasi & rekomendasi bagi pemerintah daerah.
