# Pembagian Tugas & Presentasi: Tim Asap Karhutla (Final GEMATIK VI)

**Prinsip:** presentasi dibagi menjadi **3 babak cerita, yaitu Data → Metode → Dampak**. Setiap anggota memegang satu babak
dari awal sampai akhir, **termasuk menjawab pertanyaan juri tentang babak itu**.

Alasannya, juri biasanya bertanya sesuai bagian yang baru saja dilihat. Kalau setiap orang menguasai satu babak utuh,
pertanyaan langsung jatuh ke orang yang paling paham, tim terlihat kompak, dan tidak ada momen saling lempar pertanyaan.

- PPT (Canva, versi final): https://www.canva.com/d/zWvlcPGS-P3yAIu
- Naskah lengkap tiap slide ada di **speaker notes** Canva (Presenter View).

---

## 1. Pembagian presentasi (8 menit, ±2,5 menit per orang)

### Anggota 1: Pembuka & Data (slide 1–5)
- **Isi:** judul, daftar isi, pemahaman masalah, kualitas data, EDA.
- **Pesan utama:** *"Data sengaja tidak rapi. Kami membereskannya tanpa membuang baris, dan EDA menunjukkan kelasnya
  berurutan."*
- Cocok untuk anggota yang paling lancar berbicara, karena kesan pertama juri terbentuk di sini.

### Anggota 2: Metode (slide 6–8)
- **Isi:** pra-proses, pemodelan, evaluasi.
- **Pesan utama:** *"Tanpa kebocoran data. Kami mencoba 7 model. Gabungan Ordinal Logit + CatBoost paling stabil di
  3 seed, dengan skor holdout 0,666."*
- **Berikan ke anggota yang paling paham kode.** Babak ini paling teknis dan paling sering diserang juri.

### Anggota 3: Dampak & Penutup (slide 9–13)
- **Isi:** fitur berpengaruh, rekomendasi, kesimpulan, tim, terima kasih.
- **Pesan utama:** *"Literasi digital adalah faktor terkuat. Model bisa dipakai pemda untuk skrining: 75% dari UMKM yang
  dianggap paling berisiko memang Menurun."*
- Penting bagi juri yang menilai manfaat nyata untuk pemangku kepentingan.

### Kalimat perpindahan antar-pembicara
- **1 → 2:** *"Setelah datanya bersih dan polanya terlihat, [nama] akan menjelaskan bagaimana kami membangun modelnya."*
- **2 → 3:** *"Modelnya akurat. Pertanyaannya, apa artinya bagi pemda? [nama] akan menjelaskan."*

---

## 2. Pembagian tanya jawab

**Aturan:** yang memegang babak menjawab duluan, anggota lain hanya menambahkan.

### Anggota 1: data
- **Kenapa nilai kosong tidak dibuang?** Kosongnya hanya 0,4–8% dan tidak berhubungan dengan target. Membuang baris
  berarti kehilangan ±25% data, jadi kami isi (imputasi) dan tambahkan penanda "tadinya kosong".
- **Outlier omzet?** Nilainya masih masuk akal untuk usaha besar, jadi tidak dibuang, melainkan di-`log1p` agar tidak
  mendominasi model.
- **Bagaimana memastikan split benar?** Split dilakukan paling awal sesuai protokol, dan kami cek bahwa 1.400 ID holdout
  sama persis dengan `sample_submission`.

### Anggota 2: metode
- **Bagaimana mencegah kebocoran data?** Split dilakukan pertama. Imputasi dan scaling ada di dalam Pipeline per fold.
  Tuning dan pemilihan model hanya memakai data train. Holdout dipakai sekali untuk evaluasi akhir.
- **Apa itu Ordinal Logit?** Satu "skor pertumbuhan" ditambah dua ambang: di bawah ambang 1 Menurun, di antara keduanya
  Stabil, di atas ambang 2 Tumbuh. Dipakai karena kelasnya berurutan.
- **Kenapa tidak pakai Ordinal Logit saja (di holdout 0,671)?** Model dipilih dari cross-validation, dan di sana
  gabungan lebih unggul (0,672 vs 0,665). Memilih berdasarkan holdout = memakai data uji untuk keputusan, dan itu
  melanggar aturan.
- **Kenapa bobot 0,5/0,5?** Bobot terbaik di grid bisa kebetulan cocok dengan satu pembagian fold. Bobot sederhana lalu
  dicek ulang di 2 seed lain, dan tetap unggul.
- **Mana proses tuning Optuna?** Parameter diambil dari run Optuna sebelumnya (`RUN_OPTUNA=False` agar notebook cepat).
  Bisa diulang dengan `RUN_OPTUNA=True`.
- **Kenapa tidak class balancing?** Sudah dicoba: skornya turun ke 0,647 karena model terlalu sering menebak Menurun.
- **Overfit?** CV 0,672 vs holdout 0,666. Selisihnya kecil, di bawah variasi antar-fold (±0,01).

### Anggota 3: dampak
- **Arti koefisien?** Positif mendorong ke Tumbuh, negatif menahan. Literasi digital +1,35 (terkuat), internet +0,74,
  rating +0,49, pelatihan +0,36. Penghambatnya: sektor eceran −0,39 dan modal awal −0,21.
- **Bagaimana pemda memakainya?** Hitung peluang Menurun tiap UMKM, urutkan, lalu dampingi 20% teratas. 75% di antaranya
  memang Menurun, padahal rata-ratanya hanya 27%.
- **Keterbatasan?** Datanya sintetis, jadi hasilnya korelasi, bukan sebab-akibat, dan perlu divalidasi di lapangan.
  41% UMKM Menurun masih terbaca Stabil.
- **Kenapa skor mentok ±0,67?** Semua jenis model mentok di kisaran yang sama. Kemungkinan itu batas informasi atau noise
  dari data sintetis, karena kelas Stabil tumpang tindih dengan dua kelas lain. Ini dugaan, bukan bukti pasti.

### Tips untuk semua
- **Jawab paling lama sekitar 30 detik**, dengan urutan: angka → alasan → selesai. Jawaban panjang justru memancing
  pertanyaan lanjutan.
- **Akui keterbatasan dengan tenang.** Juri cenderung menghargai kejujuran daripada klaim yang berlebihan.

---

## 3. Durasi
Naskah di speaker notes kira-kira 7–8 menit (perkiraan dari jumlah kata, belum diukur). **Latihan sekali dengan timer.**
Kalau lewat dari 8 menit, potong naskah slide 7 (detail bobot ensemble) dan slide 9 (penjelasan SHAP) lebih dulu,
karena keduanya bisa dijelaskan lagi saat tanya jawab.

---

## 4. Sebelum batas pengumpulan (16.00)

| Siapa | Tugas |
|---|---|
| Anggota 1 | Isi nama anggota di slide 1 dan 12 (Canva link di atas), ganti atau hapus foto stok di slide 12, lalu unduh ulang PPTX |
| Anggota 2 | Unggah ke Google Form: CSV `Asap Karhutla.csv`, notebook `final-asap-karhutla.ipynb`, dan PPTX terbaru |
| Anggota 3 | Baca bagian tanya jawab di atas, lalu pastikan setiap anggota tahu bagiannya |
