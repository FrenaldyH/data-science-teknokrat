# WORKFLOW — Prediksi Status Pertumbuhan UMKM Digital Lampung

> Baca ini dulu (±10 menit). Isinya: alur kerja, alasan tiap keputusan, isi per slide + naskah 8 menit, dan 10 prediksi
> pertanyaan juri. Kode lengkap ada di `solusi.ipynb` (sudah dieksekusi, semua output terlihat).

## Hasil utama (hafalkan)

- **Macro F1 holdout = 0,655** (CV di train 0,665; baseline tebak-terbanyak hanya 0,200).
- Model final: **ensemble soft-voting Logistic Regression + Random Forest + LightGBM**, plus penyesuaian bobot kelas.
- Fitur paling berpengaruh: **Skor Literasi Digital** (±26% kontribusi), lalu Platform Digital Aktif & Kualitas Internet.

## Alur kerja (10 langkah, satu kalimat "kenapa" tiap langkah)

1. **Split dulu, sesuai protokol** (`test_size=0.2, stratify, random_state=42`) di data mentah — supaya holdout identik
   dengan panitia. Dibuktikan dengan `assert`: 1.400 ID holdout = ID `sample_submission`.
2. **EDA hanya di train** — supaya keputusan tidak "mengintip" data uji.
3. **Temuan kualitas data:** nama kab/kota 30 variasi (huruf kapital) untuk 15 wilayah; nilai kosong di 8 kolom (terbanyak
   Rating 7,9%); omzet & followers sangat miring (omzet maks 1.277 juta vs median 13,8 juta).
4. **Cleaning aturan tetap:** samakan penulisan kab/kota → 15 kategori.
5. **Fitur rasio** (omzet/modal, ulasan/bulan, followers/platform, omzet/karyawan) — diuji, ternyata **tidak** menaikkan
   skor secara berarti (dilaporkan jujur).
6. **Preprocessing di dalam Pipeline:** imputasi median/modus + penanda "tadinya kosong", `log1p` untuk kolom miring,
   encoding berurutan untuk Pendidikan/Internet/Metode bayar, one-hot untuk kategori lain. Di dalam Pipeline = statistik
   dihitung hanya dari fold latih → **tidak ada kebocoran data**.
7. **Bandingkan model dengan 5-fold Stratified CV** — rata-rata 5 kali uji lebih stabil daripada satu split.
8. **Tuning LightGBM** (25 kombinasi acak) lalu **ensemble soft-voting** 3 model → CV naik 0,656 → 0,665.
9. **Bobot kelas** dipilih dari prediksi out-of-fold di train: probabilitas Menurun dikali 0,65. Alasannya: opsi
   `class_weight="balanced"` membuat model terlalu sering menebak Menurun; bobot ini mengoreksinya → OOF 0,665 → 0,671.
10. **Evaluasi sekali di holdout** → Macro F1 0,655; buat submission sesuai urutan `sample_submission` + validasi format.

## Isi per slide + naskah presentasi (8 menit ≈ 45 detik/slide)

**Slide 1 — Judul** · "Prediksi Status Pertumbuhan UMKM Digital Lampung" · nama tim.

> "Kami membangun model untuk membantu pemda menentukan UMKM mana yang perlu didampingi lebih dulu."

**Slide 2 — Masalah & data** · 7.000 UMKM, 20 fitur (profil usaha, pemilik, jejak digital), 3 kelas: Stabil 43%,
Tumbuh 30%, Menurun 27%. Metrik Macro F1 (tiap kelas dinilai setara). Split protokol 80/20 → train 5.600, holdout 1.400.

> "Karena metriknya Macro F1, kelas Menurun yang paling sedikit sama pentingnya dengan Stabil — dan justru kelas inilah
> yang paling penting bagi pemda."

**Slide 3 — Kualitas data** (gambar `figs/01_target_dan_missing.png`) · 30 variasi nama kab/kota → 15; nilai kosong di
8 kolom (≤8%); nilai ekstrem omzet & followers.

> "Data ini sengaja tidak rapi. Kami tidak membuang baris, melainkan memperbaikinya secara sistematis."

**Slide 4 — EDA** (gambar `figs/02_boxplot_per_kelas.png`, opsional `figs/03_kategori_vs_target.png`) · Literasi digital
naik tegas: median Menurun 39 → Stabil 53 → Tumbuh 67. Platform aktif, frekuensi posting, followers, ulasan, omzet ikut
naik. UMKM tumbuh lebih dekat ke pusat kota (median 7,5 km vs 12,3 km). Usia & lama usaha hampir tidak berbeda.

> "Sinyal terkuat bukan modal atau usia usaha, melainkan seberapa melek digital pemiliknya."

**Slide 5 — Pra-pemrosesan** · Normalisasi teks; imputasi median/modus + penanda kosong; log1p untuk data miring;
encoding berurutan vs one-hot; semua di dalam sklearn Pipeline (anti-kebocoran data); holdout tidak disentuh.

> "Semua langkah yang belajar dari data berada di dalam Pipeline, sehingga saat validasi tidak ada informasi yang bocor."

**Slide 6 — Pemodelan & perbandingan** (gambar `figs/05_perbandingan_model.png`) · Dummy 0,200 → LR 0,649 · RF 0,647 ·
LightGBM tuned 0,656 → Ensemble 3 model **0,665** (5-fold CV).

> "Model linear hampir setara dengan boosting — polanya relatif sederhana. Menggabungkan tiga model memberi hasil paling
> stabil."

**Slide 7 — Evaluasi** (gambar `figs/06_confusion_matrix.png`) · Holdout Macro F1 **0,655**; F1 per kelas: Menurun 0,62 ·
Stabil 0,63 · Tumbuh 0,72. **Menurun ↔ Tumbuh hampir tidak pernah tertukar (13 dari 1.400)** — hampir semua kesalahan
adalah kesalahan "bertetangga" dengan Stabil. Titik lemah: 42% UMKM Menurun (160) diprediksi Stabil.

> "Model sudah memahami urutan Menurun–Stabil–Tumbuh: ia hampir tidak pernah keliru antara Menurun dan Tumbuh. Kesalahan
> terjadi di perbatasan dengan Stabil. Skor holdout dekat dengan CV, artinya model tidak overfit."

**Slide 8 — Fitur berpengaruh** (gambar `figs/07_feature_importance.png`) · Literasi digital ±26%, platform digital aktif,
kualitas internet, rating, frekuensi posting, jarak ke pusat kota.

**Slide 9 — Kesimpulan & rekomendasi** ·

- Prioritaskan pendampingan UMKM dengan **literasi digital rendah** (pelatihan literasi digital).
- Dorong **kehadiran multi-platform** & konsistensi posting.
- **Infrastruktur internet** untuk UMKM yang jauh dari pusat kota.
- Gunakan model sebagai **alat skrining**: urutkan UMKM berdasarkan peluang "Menurun" untuk menentukan antrean pendampingan.
- Catatan: data sintetis & hubungan ini korelasi, bukan sebab-akibat — perlu divalidasi lapangan.

## 10 prediksi pertanyaan juri + jawaban

1. **Bagaimana memastikan tidak ada data leakage?** Split dilakukan pertama sesuai protokol; preprocessing di dalam
   Pipeline sehingga dihitung ulang per fold; pemilihan model, tuning, dan bobot kelas hanya dari CV/OOF di train;
   holdout dipakai sekali untuk evaluasi akhir.
2. **Kenapa Macro F1, bukan akurasi?** Itu metrik lomba; secara bisnis kelas Menurun (terkecil) paling penting, dan
   akurasi bisa tinggi walau kelas kecil diabaikan (Dummy akurasi 43% tapi Macro F1 hanya 0,20).
3. **Kenapa ensemble?** LR (linear) dan model pohon membuat kesalahan berbeda; rata-rata probabilitas menutupi kesalahan
   masing-masing → CV naik dari 0,656 (model tunggal terbaik) ke 0,665.
4. **Apa itu bobot kelas 0,65 untuk Menurun?** Probabilitas Menurun dikali 0,65 sebelum memilih kelas. Dipilih dari
   prediksi out-of-fold train karena `class_weight="balanced"` membuat Menurun terlalu sering ditebak.
5. **Kalau pemda ingin menangkap sebanyak mungkin UMKM Menurun?** Saat ini 42% UMKM Menurun diprediksi Stabil (recall
   0,55, precision 0,72 — kalau model bilang "Menurun", 72% benar). Bobot Menurun bisa dinaikkan → lebih banyak tertangkap
   dengan konsekuensi lebih banyak alarm palsu. Kami mengoptimalkan Macro F1 sesuai lomba; untuk kebijakan nyata,
   bobot disesuaikan dengan anggaran pendampingan.
6. **Kenapa missing tidak dibuang?** Membuang baris membuang informasi dan bisa merusak split; kami imputasi + tambah
   penanda kosong karena "kosong" sendiri bisa bermakna.
7. **Kenapa fitur rasio tidak dipakai/berpengaruh kecil?** Diuji dengan CV: tanpa rasio 0,650 vs dengan rasio 0,644 pada
   LightGBM balanced — tidak membantu berarti. Kami laporkan apa adanya.
8. **Apakah model overfit?** CV 0,665 vs holdout 0,655 — selisih kecil, sesuai simpangan antar fold (±0,007–0,014).
9. **Kenapa skor tidak lebih tinggi dari ±0,66?** Kelas Stabil tumpang tindih dengan dua kelas lain (lihat boxplot);
   kemungkinan ada noise bawaan data sintetis. Semua model berbeda jenis mentok di kisaran yang sama — indikasi batas
   informasi dalam fitur (dugaan, bukan bukti pasti).
10. **Bagaimana cara pemda memakai model ini?** Masukkan profil UMKM → dapat probabilitas tiap status → urutkan berdasarkan
    peluang Menurun → prioritas pendampingan; fitur berpengaruh menunjukkan jenis intervensi (literasi digital,
    platform, internet).

## File yang dikumpulkan

- `hasil/<NamaTim>.csv` — prediksi 1.400 ID holdout
- `solusi.ipynb` — kode lengkap + output
- PPT (Canva, export PPTX/PDF)
