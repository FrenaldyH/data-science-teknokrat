# Skrip Presentasi Tim Asap Karhutla (Final GEMATIK VI)

**Alur cerita: Data → Metode → Dampak.** Setiap anggota memegang satu babak dari awal sampai akhir, termasuk menjawab
pertanyaan juri tentang babak itu. Total 8 menit, sekitar 2,5 menit per orang.

| Babak | Pembicara | Slide | Durasi |
|---|---|---|---|
| 1. Pembuka & Data | **Mitra Partogi** | 1–5 | ±2,5 menit |
| 2. Metode | **Frenaldy Bestabba Hasugian** | 6–8 | ±2,5 menit |
| 3. Dampak & Penutup | **Farrel Jatmiko Aji** | 9–12 | ±2,5 menit |

> Pembagian di atas mengikuti urutan nama di slide 1. **Tukar sesuai kekuatan masing-masing.** Babak 2 sebaiknya
> dipegang anggota yang paling paham kode, karena bagian ini paling sering ditanya juri.

---

## Babak 1: Mitra Partogi (slide 1–5)

**Pesan utama:** *data sengaja tidak rapi, kami membereskannya tanpa membuang baris, dan literasi digital terlihat paling
membedakan kelas.*

**Slide 1: Judul (±15 detik)**
> "Selamat siang, Bapak/Ibu juri. Kami Tim Asap Karhutla dari ITS: saya Mitra, bersama Frenaldy dan Farrel. Kami
> membangun model untuk memprediksi status pertumbuhan UMKM digital di Lampung, dengan hasil akhir Macro F1 0,666 di data
> holdout."

**Slide 2: Daftar isi (±5 detik)**
> "Presentasi kami terbagi tiga: data, metode, lalu dampaknya untuk pemda."

**Slide 3: Pemahaman masalah (±40 detik)**
> "Pemda ingin tahu UMKM mana yang perlu didampingi lebih dulu dalam program digitalisasi. Jadi tugasnya klasifikasi tiga
> kelas: Menurun, Stabil, dan Tumbuh. Datanya 7.000 UMKM dengan 20 fitur profil dan jejak digital.
> Kelasnya tidak seimbang: Stabil 43%, Tumbuh 30%, Menurun 27%. Karena itu metriknya Macro F1, yang menilai setiap kelas
> setara. Ini penting karena kelas yang paling ingin ditemukan pemda justru Menurun, yang paling sedikit.
> Sesuai protokol, data kami bagi 80:20 menjadi 5.600 train dan 1.400 holdout."

**Slide 4: Kualitas data (±45 detik)**
> "Data mentahnya sengaja tidak rapi, dan kami menemukan tiga masalah. Pertama, nama kabupaten/kota punya 30 variasi
> tulisan untuk 15 daerah. Kedua, ada nilai kosong di 8 kolom, paling banyak 7,9% di Rating. Ketiga, ada nilai ekstrem:
> omzet maksimal 1,2 miliar, padahal mediannya hanya 13,8 juta.
> Langkah pertama kami adalah split sesuai protokol, sebelum eksplorasi apa pun, dan kami verifikasi bahwa ID holdout
> sama persis dengan sample submission. Semua eksplorasi berikutnya **hanya memakai data train**."

**Slide 5: EDA (±50 detik)**
> *(tunjuk boxplot Skor_Literasi_Digital di kiri atas)*
> "Temuan paling kuat ada di literasi digital. Median skornya naik jelas dari Menurun 39, ke Stabil 53, lalu Tumbuh 67.
> Pola bertahap yang sama terlihat di jumlah platform aktif, frekuensi posting, followers, ulasan, dan omzet. Artinya,
> kelasnya berurutan.
> UMKM yang tumbuh juga lebih dekat ke pusat kota, dengan median 7,5 km dibanding 12,3 km. Sebaliknya, usia pemilik dan
> lama usaha hampir sama di ketiga kelas, jadi kurang informatif."

**Perpindahan ke Frenaldy:**
> "Setelah datanya bersih dan polanya terlihat, Frenaldy akan menjelaskan bagaimana kami membangun modelnya."

---

## Babak 2: Frenaldy Bestabba Hasugian (slide 6–8)

**Pesan utama:** *tanpa kebocoran data, 7 model dibandingkan, dan gabungan Ordinal Logit + CatBoost paling stabil
(CV 0,672 di 3 seed, holdout 0,666).*

**Slide 6: Pre-processing (±45 detik)**
> "Pertama, teks kami seragamkan sehingga 30 variasi nama kembali menjadi 15 kab/kota. Nilai kosong tidak kami buang,
> karena itu berarti kehilangan sekitar 30% baris. Untuk model linear, nilai kosong diisi dengan IterativeImputer, yang
> memperkirakannya dari fitur lain, ditambah penanda 'tadinya kosong'. Model pohon menangani nilai kosong secara
> langsung. Nilai ekstrem diredam dengan transformasi log, bukan dihapus.
> Yang penting, semua langkah ini ada **di dalam Pipeline**, sehingga saat cross-validation statistiknya hanya dihitung
> dari fold latih. Tidak ada kebocoran data. Fitur rasio juga sudah kami uji, tapi tidak menaikkan skor (0,664 vs
> 0,666), jadi tidak dipakai."

**Slide 7: Modelling & validasi (±60 detik). Ini slide terpenting.**
> "Kami membandingkan 7 model dengan 5-fold stratified cross-validation, hanya di data train.
> Hasil yang menarik: Logistic Regression yang sederhana mendapat 0,667, setara dengan CatBoost yang sudah di-tuning
> dengan Optuna, juga 0,667.
> Kami juga menulis sendiri **Ordinal Logit**, karena kelasnya berurutan. Model ini membuat satu skor pertumbuhan dengan
> dua ambang batas: di bawah ambang pertama Menurun, di antara keduanya Stabil, di atas ambang kedua Tumbuh.
> Model final kami adalah gabungan Ordinal Logit dan CatBoost dengan bobot 50:50, dengan CV 0,673. Ordinal menangkap
> tren linear, CatBoost menangkap interaksi non-linear, dan kesalahan keduanya berbeda sehingga saling menutupi. Kami uji
> ulang dengan 3 seed pembagian fold yang berbeda, dan hasilnya stabil di 0,672, jadi bukan kebetulan."

**Slide 8: Evaluasi holdout (±50 detik)**
> "Model dilatih ulang di seluruh train, lalu holdout dievaluasi **satu kali**. Hasilnya Macro F1 0,666, sangat dekat
> dengan CV 0,672, jadi model tidak overfit. F1 per kelas: Menurun 0,65, Stabil 0,65, Tumbuh 0,70.
> *(tunjuk confusion matrix)* Model hampir tidak pernah tertukar antara Menurun dan Tumbuh, hanya 7 dari 1.400.
> Kesalahan hampir semuanya terjadi di sekitar Stabil, dan itu wajar karena Stabil adalah kelas tengah. Kelemahan utama
> kami: 41% UMKM yang sebenarnya Menurun masih terbaca Stabil."

**Perpindahan ke Farrel:**
> "Modelnya sudah tervalidasi. Pertanyaannya, apa artinya bagi pemda? Farrel akan menjelaskan."

---

## Babak 3: Farrel Jatmiko Aji (slide 9–12)

**Pesan utama:** *literasi digital adalah faktor terkuat, dan model bisa dipakai pemda untuk skrining: 75% dari 20% UMKM
paling berisiko memang Menurun.*

**Slide 9: Fitur berpengaruh (±40 detik)**
> "Karena Ordinal Logit memakai satu skor pertumbuhan, setiap koefisien mudah dibaca: positif mendorong ke arah Tumbuh,
> negatif menahan.
> Pendorong terbesar adalah literasi digital (+1,35), jauh di atas yang lain, disusul kualitas internet (+0,74), rating
> pelanggan (+0,49), dan pernah ikut pelatihan (+0,36). Penghambatnya antara lain sektor perdagangan eceran (−0,39) dan
> modal awal (−0,21). Hasil SHAP dari CatBoost sepakat: literasi digital paling kuat."

**Slide 10: Rekomendasi untuk pemda (±45 detik)**
> "Cara pakai praktisnya: model menghitung skor peluang Menurun untuk setiap UMKM, lalu pemda mengurutkan antrean
> pendampingan dari yang paling berisiko.
> Kalau pemda mendampingi 20% UMKM dengan skor tertinggi, 75% di antaranya memang Menurun, hampir tiga kali lipat
> dibanding memilih acak (27%). Jadi anggaran pendampingan jauh lebih tepat sasaran.
> Fokus intervensinya mengikuti temuan fitur: pelatihan literasi digital, pelatihan dan adopsi QRIS, serta perbaikan
> internet di daerah. Model juga perlu dievaluasi berkala."

**Slide 11: Kesimpulan (±25 detik)**
> "Kesimpulannya: Macro F1 holdout 0,666, stabil di CV. Gabungan Ordinal Logit dan CatBoost adalah model terbaik, dan
> prosesnya bebas kebocoran data. Literasi digital adalah penentu terkuat pertumbuhan, dan model bisa dipakai untuk
> skrining risiko. Catatannya, datanya sintetis, jadi perlu validasi di lapangan. Satu kalimat penutup: **melek digital
> adalah kunci UMKM tumbuh.**"

**Slide 12: Terima kasih (±5 detik)**
> "Terima kasih. Kode lengkap ada di final-asap-karhutla.ipynb. Kami siap menerima pertanyaan."

---

## Tanya jawab

**Aturan:** yang memegang babak menjawab duluan, anggota lain hanya menambahkan. Jawab paling lama sekitar 30 detik
dengan urutan: angka → alasan → selesai.

### Mitra: data
| Pertanyaan | Jawaban |
|---|---|
| Kenapa nilai kosong tidak dibuang? | Per kolom hanya 0,4–7,9%, tapi kalau digabung sekitar 30% baris punya minimal satu nilai kosong. Membuangnya berarti kehilangan banyak data, jadi kami isi dan tambahkan penanda "tadinya kosong". |
| Outlier omzet kenapa tidak dibuang? | Nilainya masih masuk akal untuk usaha besar. Kami pakai `log1p` supaya tidak mendominasi model, tanpa kehilangan baris. |
| Bagaimana memastikan split benar? | Split dilakukan paling awal, persis sesuai protokol, dan ada pengecekan bahwa 1.400 ID holdout sama dengan `sample_submission`. |
| Kenapa Macro F1, bukan akurasi? | Model yang selalu menjawab "Stabil" sudah dapat akurasi 43%, tapi Macro F1-nya hanya 0,20. Macro F1 memaksa model bagus di semua kelas, termasuk Menurun. |

### Frenaldy: metode
| Pertanyaan | Jawaban |
|---|---|
| Bagaimana mencegah kebocoran data? | Split dilakukan pertama. Imputasi dan scaling ada di dalam Pipeline per fold. Tuning dan pemilihan model hanya di train. Holdout dipakai sekali. |
| Apa itu Ordinal Logit? | Satu skor pertumbuhan dengan dua ambang: di bawah ambang 1 Menurun, di antara keduanya Stabil, di atas ambang 2 Tumbuh. Cocok karena kelasnya berurutan. |
| Di holdout Ordinal Logit sendirian 0,671. Kenapa tidak pakai itu? | Model dipilih dari CV, dan di sana gabungan lebih unggul (0,672 vs 0,665). Memilih berdasarkan holdout berarti memakai data uji untuk keputusan, dan itu melanggar aturan. |
| Kenapa bobot 0,5/0,5? | Bobot terbaik di grid bisa kebetulan cocok dengan satu pembagian fold. Kami pilih bobot sederhana, lalu cek ulang di 2 seed lain, dan hasilnya tetap unggul. |
| Mana proses tuning Optuna? | Parameter diambil dari run Optuna sebelumnya. Di notebook ada `RUN_OPTUNA = False` supaya cepat, dan bisa diulang dengan `True`. |
| Kenapa tidak pakai class balancing? | Sudah dicoba: skornya turun ke 0,647 karena model terlalu sering menebak Menurun. |
| Apakah overfit? | Tidak. CV 0,672 vs holdout 0,666, selisihnya di bawah variasi antar-fold (±0,01). |

### Farrel: dampak
| Pertanyaan | Jawaban |
|---|---|
| Apa arti koefisiennya? | Positif mendorong ke Tumbuh, negatif menahan, dihitung per 1 standar deviasi. Literasi digital +1,35 adalah yang terkuat. |
| Bagaimana pemda memakainya? | Hitung peluang Menurun tiap UMKM, urutkan, lalu dampingi 20% teratas. 75% di antaranya memang Menurun, padahal rata-ratanya 27%. |
| Apa keterbatasannya? | Datanya sintetis, dan hasilnya menunjukkan korelasi, bukan sebab-akibat, jadi perlu validasi lapangan. 41% UMKM Menurun masih terbaca Stabil. Untuk itu pemda sebaiknya memakai skor peluang, bukan label keras. |
| Kenapa skor mentok sekitar 0,67? | Semua jenis model, dari linear, boosting, SVM, neural net, sampai stacking, mentok di kisaran yang sama. Dugaan kami, itu batas informasi atau noise di data, karena kelas Stabil tumpang tindih dengan dua kelas lain. Untuk naik, perlu data tambahan seperti riwayat omzet. |

### Tips untuk semua
- **Akui keterbatasan dengan tenang.** Juri cenderung menghargai kejujuran daripada klaim yang berlebihan.
- **Untuk setiap angka, jelaskan artinya.** Contoh: "0,666, dekat dengan CV, artinya tidak overfit."
- **Latihan sekali dengan timer.** Kalau lewat dari 8 menit, potong lebih dulu detail bobot ensemble (slide 7) dan
  penjelasan SHAP (slide 9), karena keduanya bisa dijelaskan lagi saat tanya jawab.
