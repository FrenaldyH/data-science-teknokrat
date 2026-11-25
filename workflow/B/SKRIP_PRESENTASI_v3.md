---
title: SKRIP_PRESENTASI.md

---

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

**Pesan utama:** *masalahnya jelas dan berdampak bagi pemda, datanya kami pisahkan dengan disiplin sebelum disentuh,
dan aktivitas digital, terutama literasi digital, adalah pembeda utama ketiga kelas.*

**Tujuan babak ini:** juri paham (1) apa masalahnya dan kenapa penting, (2) bahwa kami jujur terhadap protokol
data, dan (3) pola apa di data yang nanti menjadi dasar pilihan model Frenaldy.

**Slide 1: Judul (±15 detik)**
> "Assalamualaikum warahmatullahi wabarakatuh, salam sejahtera bagi kita semua, Shalom, Om Swastiastu, Namo Buddhaya,
> Salam Kebajikan. Selamat siang, Bapak dan Ibu dewan juri.
> Kami Tim Asap Karhutla dari Institut Teknologi Sepuluh Nopember. Saya Mitra Partogi, bersama rekan saya Frenaldy
> Bestabba Hasugian dan Farrel Jatmiko Aji. Hari ini kami memaparkan model untuk memprediksi status pertumbuhan UMKM
> digital di Provinsi Lampung."

**Slide 2: Daftar isi (±10 detik)**
> "Paparan kami terdiri dari sembilan bagian yang terbagi ke dalam tiga babak. Saya akan membahas masalah dan datanya,
> Frenaldy membahas pemodelan dan evaluasinya, lalu Farrel membahas dampak dan rekomendasinya untuk pemerintah daerah."

**Slide 3: Pemahaman masalah (±40 detik)**
> "Kita mulai dari masalahnya. Pemerintah daerah punya program pendampingan digitalisasi UMKM, tetapi sumber dayanya
> terbatas, sehingga tidak semua UMKM bisa didampingi sekaligus. Pemda perlu tahu UMKM mana yang harus didahulukan.
> Karena itu, tugas kami adalah memprediksi status pertumbuhan setiap UMKM ke dalam tiga kelas: **Menurun, Stabil,
> atau Tumbuh**.
> Datanya berisi 7.000 UMKM dengan 19 fitur, mencakup profil usaha, profil pemilik, dan jejak digitalnya.
> Sebaran kelasnya tidak seimbang: Stabil 43%, Tumbuh 30%, dan Menurun hanya 27%. Padahal kelas yang paling penting
> bagi pemda justru Menurun. Karena itu metriknya **Macro F1**, yang memberi bobot sama untuk setiap kelas. Sebagai
> gambaran, model yang selalu menebak 'Stabil' sudah mendapat akurasi 43%, tetapi Macro F1-nya hanya sekitar 0,20.
> Sesuai protokol panitia, data dibagi 80:20 menjadi 5.600 data latih dan 1.400 data holdout untuk evaluasi akhir."

**Slide 4: Kualitas data (±50 detik)**
> "Data mentah ini sengaja dibuat tidak rapi, dan kami menemukan tiga masalah utama.
> *(tunjuk ikon pertama)* **Pertama, teks tidak konsisten.** Kolom kabupaten/kota punya 30 variasi penulisan, misalnya
> 'BANDAR LAMPUNG' dengan huruf kapital dan 'Bandar Lampung', padahal sebenarnya hanya ada 15 kabupaten/kota.
> *(tunjuk grafik kanan)* **Kedua, nilai kosong** di 8 kolom. Yang terbanyak di kolom Rating, yaitu 7,9% atau 443 baris.
> **Ketiga, nilai ekstrem.** Omzet tertinggi sekitar 1,28 miliar rupiah per bulan, padahal mediannya hanya 13,8 juta.
> *(tunjuk dua ikon terakhir)* Sebelum menyentuh semua masalah ini, langkah pertama kami adalah **split data**, persis
> sesuai protokol: 80:20, stratified, random_state 42. Kami juga memastikan 1.400 ID holdout sama persis dengan
> sample submission. Dengan begitu, semua temuan setelah ini **hanya berasal dari data latih**, dan holdout tetap
> bersih untuk evaluasi akhir.
> Ketiga masalah tadi kami tangani tanpa membuang satu baris pun. Caranya akan dijelaskan Frenaldy."

**Slide 5: EDA (±50 detik)**
> "Berikutnya eksplorasi data, yang juga hanya memakai data latih. Grafik ini membandingkan sebaran fitur numerik pada
> ketiga kelas: merah Menurun, abu-abu Stabil, hijau Tumbuh.
> *(tunjuk boxplot Skor_Literasi_Digital di kiri atas)* Temuan paling kuat ada di **literasi digital**. Mediannya naik
> jelas: 39 pada kelas Menurun, 53 pada Stabil, dan 67 pada Tumbuh. Kotak Menurun dan Tumbuh bahkan tidak saling
> tumpang tindih.
> *(sapukan tangan ke baris atas dan tengah)* Pola naik bertahap yang sama juga terlihat pada jumlah platform digital
> aktif, frekuensi posting, followers, jumlah ulasan, dan omzet. Lokasi juga berperan: median jarak UMKM yang Tumbuh ke
> pusat kota 7,5 km, sedangkan yang Menurun 12,3 km.
> *(tunjuk Lama_Usaha_Bulan di baris bawah)* Sebaliknya, lama usaha dan usia pemilik hampir sama di ketiga kelas,
> sehingga kurang membantu membedakan.
> Dari sini kami menarik dua kesimpulan. Pertama, **aktivitas digital adalah pembeda utama**. Kedua, **kelasnya
> berurutan**: dari Menurun, ke Stabil, lalu ke Tumbuh. Urutan inilah yang nanti kami manfaatkan dalam pemodelan."

**Perpindahan ke Frenaldy:**
> "Itu gambaran masalah dan datanya. Selanjutnya, Frenaldy akan menjelaskan bagaimana kami membersihkan data ini dan
> membangun modelnya. Silakan, Frenaldy."

> **Catatan untuk slide 3:** slide masih menulis "20 fitur", padahal data hanya punya **19 fitur** (21 kolom dikurangi
> `ID` dan target). Ubah slide menjadi 19, atau ucapkan "20 kolom" kalau slide tidak diubah.

---

## Babak 2: Frenaldy Bestabba Hasugian (slide 6–8)

**Pesan utama:** *seluruh pra-pemrosesan bebas kebocoran, 7 model dibandingkan secara adil, dan gabungan Ordinal Logit +
CatBoost dipilih karena paling stabil (CV 0,672 di 3 seed). Di holdout skornya 0,666, jadi model tidak overfit.*

**Tujuan babak ini:** juri yakin bahwa (1) prosesnya bersih dari kebocoran data, (2) pilihan model punya alasan yang
jelas, bukan coba-coba, dan (3) skor holdout bisa dipercaya.

**Slide 6: Pre-processing (±45 detik)**
> "Terima kasih, Mitra. Saya akan menjelaskan bagaimana tiga masalah tadi kami tangani.
> *(tunjuk judul kecil di atas kolom)* Prinsip utamanya: **semua langkah ada di dalam sklearn Pipeline**. Artinya, saat
> cross-validation, statistik seperti rata-rata untuk imputasi dihitung ulang hanya dari fold latih. Fold validasi
> tidak pernah ikut 'mengintip', sehingga tidak ada kebocoran data.
> *(tunjuk kolom dari kiri ke kanan)* **Pertama, normalisasi teks**: spasi dibersihkan dan huruf kapital diseragamkan,
> sehingga 30 variasi nama kembali menjadi 15 kabupaten/kota. **Kedua, imputasi**: nilai kosong tidak dibuang. Untuk
> model linear, kami memakai IterativeImputer, yang memperkirakan nilai kosong dari fitur lain, ditambah penanda
> 'tadinya kosong'. Model pohon menangani nilai kosong secara langsung. **Ketiga, transformasi log1p** pada kolom yang
> ekstrem, seperti omzet dan followers, untuk meredam nilai ekstrem tanpa menghapus baris. **Keempat, encoding**: kolom
> yang berurutan, seperti pendidikan dan kualitas internet, diubah menjadi angka berurutan, sedangkan kab/kota dan
> sektor memakai one-hot.
> Terakhir, kami juga menguji fitur rasio dan interaksi. Skornya justru sedikit turun, 0,664 dibanding 0,666, jadi
> fitur itu tidak kami pakai."

**Slide 7: Modelling & validasi (±60 detik). Ini slide terpenting.**
> "Selanjutnya pemodelan. Kami membandingkan 7 model dengan 5-fold stratified cross-validation, **hanya di data
> latih**. Skor di slide ini adalah Macro F1 out-of-fold, yaitu skor dari prediksi setiap baris saat baris itu tidak
> ikut dilatih. Di slide kami tampilkan lima yang terpenting. Tiga lainnya, yaitu Random Forest, LightGBM, dan
> HistGradientBoosting, skornya lebih rendah.
> *(tunjuk kotak pertama dan keempat)* Temuan pertama: Logistic Regression yang sederhana mendapat 0,667, setara dengan
> CatBoost yang sudah di-tuning dengan Optuna. Artinya, pola di data ini sebagian besar linear.
> *(tunjuk kotak Ordinal Logit)* Karena kelasnya berurutan, seperti yang ditunjukkan Mitra, kami juga menulis sendiri
> **Ordinal Logit**. Model ini menghitung satu skor pertumbuhan untuk setiap UMKM, lalu memakai dua ambang batas: di
> bawah ambang pertama Menurun, di antara keduanya Stabil, dan di atas ambang kedua Tumbuh.
> Namun selisih antar-model terbaik hanya sekitar 0,003, lebih kecil dari variasi antar-fold yang sekitar 0,01. Jadi
> kami tidak bisa sekadar memilih angka tertinggi.
> *(tunjuk kotak Ensemble)* Solusinya adalah **ensemble**: rata-rata probabilitas Ordinal Logit dan CatBoost dengan
> bobot 50:50. Ordinal menangkap tren linear, CatBoost menangkap interaksi non-linear, dan kesalahan keduanya berbeda
> sehingga saling menutupi. Hasilnya 0,673. Untuk memastikan ini bukan kebetulan, kami ulang dengan 3 seed pembagian
> fold yang berbeda. Rata-ratanya 0,672, tetap di atas setiap model tunggal."

**Slide 8: Evaluasi holdout (±50 detik)**
> "Setelah model dipilih, model dilatih ulang di seluruh data latih, lalu dievaluasi **satu kali** pada 1.400 UMKM
> holdout.
> Hasilnya **Macro F1 0,666**. Angka ini sangat dekat dengan CV 0,672. Selisihnya 0,006, lebih kecil dari variasi
> antar-fold, sehingga model **tidak overfit**. F1 per kelas cukup seimbang: Menurun 0,65, Stabil 0,65, Tumbuh 0,70.
> *(tunjuk sudut kanan atas dan kiri bawah confusion matrix kiri)* Yang paling penting, model hampir tidak pernah
> tertukar antara dua kelas ekstrem: Menurun dan Tumbuh hanya tertukar 7 kali dari 1.400 data.
> *(tunjuk kolom tengah)* Hampir semua kesalahan terjadi di sekitar kelas Stabil. Ini wajar, karena Stabil adalah
> kelas tengah yang berbatasan dengan dua kelas lain.
> *(tunjuk angka 0,41 di matriks kanan)* Kelemahan utama kami: 41% UMKM yang sebenarnya Menurun masih terbaca Stabil.
> Namun saat model menyebut sebuah UMKM 'Menurun', tebakannya benar 74%. Jadi daftar yang ditandai model bisa
> dipercaya."

**Perpindahan ke Farrel:**
> "Modelnya sudah tervalidasi. Pertanyaan berikutnya: apa artinya bagi pemerintah daerah? Farrel akan menjelaskan.
> Silakan, Farrel."

---

## Babak 3: Farrel Jatmiko Aji (slide 9–12)

**Pesan utama:** *literasi digital adalah faktor terkuat, dan model ini siap dipakai pemda sebagai alat skrining: dari
20% UMKM paling berisiko, 75% memang Menurun, hampir tiga kali lipat dibanding memilih acak.*

**Tujuan babak ini:** juri melihat bahwa model ini (1) bisa dijelaskan, (2) menghasilkan rekomendasi yang konkret, dan
(3) dipaparkan dengan jujur beserta keterbatasannya.

**Slide 9: Fitur berpengaruh (±40 detik)**
> "Terima kasih, Frenaldy. Keuntungan Ordinal Logit adalah koefisiennya mudah dibaca. Karena semua kelas memakai satu
> skor pertumbuhan, koefisien positif mendorong UMKM ke arah Tumbuh, dan koefisien negatif menahannya. Angkanya adalah
> efek kenaikan satu simpangan baku pada fitur tersebut.
> *(tunjuk batang hijau teratas di grafik)* Pendorong terbesar adalah **literasi digital, +1,35**, hampir dua kali
> lipat faktor berikutnya. Setelah itu kualitas internet +0,74, rating pelanggan +0,49, dan pernah ikut pelatihan
> +0,36.
> *(tunjuk batang merah)* Penghambatnya antara lain sektor perdagangan eceran −0,39 dibanding sektor lain, dan modal
> awal −0,21. Artinya, modal besar saja tidak menjamin pertumbuhan jika aktivitas digitalnya rendah.
> Kami juga mengecek dengan SHAP dari CatBoost, dan hasilnya sepakat: literasi digital adalah faktor paling kuat."

**Slide 10: Rekomendasi untuk pemda (±50 detik)**
> "Lalu bagaimana pemda memakainya? *(tunjuk 'Cara pakai model' di kanan)* Caranya empat langkah. Pertama, model
> menghitung **skor peluang Menurun** untuk setiap UMKM. Kedua, UMKM diurutkan dari skor tertinggi. Ketiga, pemda
> mendampingi yang paling berisiko lebih dulu. Keempat, model dievaluasi ulang secara berkala dengan data terbaru.
> *(tunjuk kalimat di atas)* Hasilnya terukur di holdout: kalau pemda mendampingi 20% UMKM dengan skor tertinggi,
> **75% di antaranya memang Menurun**. Jika dipilih acak, angkanya hanya 27%. Jadi anggaran pendampingan hampir **tiga
> kali lebih tepat sasaran**.
> *(tunjuk tiga ikon)* Isi pendampingannya mengikuti temuan tadi. Kelompok berisiko ini memang tertinggal: median
> literasi digitalnya 37, dibanding 53 untuk seluruh UMKM. 58% memiliki internet rendah, dan 39% masih hanya menerima
> tunai. Karena itu fokusnya tiga: **pelatihan literasi digital**, **pelatihan dan adopsi QRIS**, serta **perbaikan
> akses internet** di daerah tersebut."

**Slide 11: Kesimpulan (±30 detik)**
> "Sebagai penutup, ada empat kesimpulan.
> Pertama, model gabungan Ordinal Logit dan CatBoost mencapai **Macro F1 0,666 di holdout**, konsisten dengan CV 0,672,
> dan seluruh prosesnya bebas kebocoran data.
> Kedua, **literasi digital adalah penentu terkuat** pertumbuhan UMKM.
> Ketiga, model ini **siap dipakai untuk skrining**: 75% dari 20% UMKM berisiko tertinggi memang Menurun.
> Keempat, datanya sintetis dan hasilnya menunjukkan hubungan, bukan sebab-akibat, sehingga perlu validasi di lapangan
> sebelum dipakai untuk kebijakan.
> Jika harus diringkas dalam satu kalimat: **melek digital adalah kunci UMKM tumbuh.**"

**Slide 12: Terima kasih (±10 detik)**
> "Demikian paparan dari Tim Asap Karhutla. Seluruh kode kami tersedia di notebook final-asap-karhutla.ipynb dan dapat
> diperiksa. Terima kasih atas perhatian Bapak dan Ibu dewan juri. Kami siap menerima pertanyaan."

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
| Kenapa split sebelum EDA? | Kalau kami melihat holdout saat eksplorasi, keputusan kami (fitur, cara imputasi) ikut terpengaruh data uji, dan skor akhirnya jadi terlalu optimis. Jadi holdout kami kunci dari awal. |
| Kenapa stratified? | Supaya proporsi 27/43/30 sama di train dan holdout. Ini juga sudah ditetapkan di protokol panitia. |
| Apakah nilai kosongnya acak? | Hampir. Saat kolom kosong, proporsi kelasnya tetap sekitar 27/43/30, sama dengan keseluruhan data. Jadi aman diisi, dan kami tetap menambahkan penanda "tadinya kosong" untuk berjaga-jaga. |
| Jarak ke pusat kota tidak ada di grafik? | Benar, angka 7,5 vs 12,3 km berasal dari tabel median per kelas di notebook, bukan dari boxplot di slide. |

### Frenaldy: metode
| Pertanyaan | Jawaban |
|---|---|
| Bagaimana mencegah kebocoran data? | Split dilakukan pertama. Imputasi, scaling, dan encoding ada di dalam Pipeline, sehingga dihitung ulang per fold. Tuning dan pemilihan model hanya di train. Holdout dipakai sekali. |
| Apa itu Macro F1 OOF? | Setiap baris train diprediksi oleh model yang tidak melihat baris itu saat dilatih (out-of-fold). Dari 5.600 prediksi itu kami hitung satu Macro F1. |
| Apa itu Ordinal Logit? | Satu skor pertumbuhan dengan dua ambang: di bawah ambang 1 Menurun, di antara keduanya Stabil, di atas ambang 2 Tumbuh. Cocok karena kelasnya berurutan. Kami menulisnya sendiri karena sklearn belum menyediakan. |
| Kenapa IterativeImputer, bukan median? | Fitur terkuat, literasi digital, kosong 6,4%. IterativeImputer menebaknya dari fitur lain, jadi lebih akurat daripada satu angka median. Selisih skornya kecil (≤0,002), tapi caranya lebih masuk akal. |
| Kenapa ensemble kalau selisihnya kecil? | Selisih antar-model tunggal (±0,003) masih di dalam noise. Ensemble konsisten unggul di 3 seed (rata-rata 3 seed: 0,672 vs Ordinal 0,665 dan CatBoost 0,668), jadi peningkatannya nyata. |
| Di holdout Ordinal Logit sendirian 0,671. Kenapa tidak pakai itu? | Model dipilih dari CV, dan di sana gabungan lebih unggul (0,672 vs 0,665). Memilih berdasarkan holdout berarti memakai data uji untuk keputusan, dan itu melanggar aturan. |
| Kenapa bobot 0,5/0,5? | Bobot terbaik di grid (0,673) hanya unggul 0,001, dan bisa kebetulan cocok dengan satu pembagian fold. Kami pilih bobot sederhana, lalu cek ulang di 2 seed lain, dan hasilnya tetap unggul. |
| Mana proses tuning Optuna? | Parameter diambil dari run Optuna sebelumnya. Di notebook ada `RUN_OPTUNA = False` supaya cepat, dan bisa diulang dengan `True`. |
| Kenapa tidak pakai class balancing? | Sudah dicoba: skornya turun ke 0,647 karena model terlalu sering menebak Menurun. |
| Apakah overfit? | Tidak. CV 0,672 vs holdout 0,666, selisihnya di bawah variasi antar-fold (±0,01). |

### Farrel: dampak
| Pertanyaan | Jawaban |
|---|---|
| Apa arti koefisiennya? | Positif mendorong ke Tumbuh, negatif menahan, dihitung per 1 simpangan baku. Literasi digital +1,35 adalah yang terkuat. Untuk sektor dan kab/kota, angkanya dibandingkan dengan kategori lain. |
| Kenapa modal awal negatif? | Efeknya kecil (−0,21) dan dihitung setelah faktor digital diperhitungkan. Artinya, dengan literasi dan aktivitas digital yang sama, modal besar tidak memberi keunggulan. Ini hubungan, bukan sebab-akibat. |
| Bagaimana pemda memakainya? | Hitung peluang Menurun tiap UMKM, urutkan, lalu dampingi dari atas. Di holdout, 75% dari 20% teratas memang Menurun, padahal rata-ratanya 27%. |
| Kenapa 20%? | Itu contoh kuota pendampingan. Batasnya bisa diubah sesuai anggaran pemda, karena model memberi skor peluang, bukan hanya label. |
| Apa keterbatasannya? | Datanya sintetis, dan hasilnya menunjukkan hubungan, bukan sebab-akibat, jadi perlu validasi lapangan. 41% UMKM Menurun masih terbaca Stabil. Karena itu pemda sebaiknya memakai skor peluang, bukan label keras. |
| Kenapa skor mentok sekitar 0,67? | Tujuh model dari keluarga berbeda (linear, ordinal, random forest, empat jenis boosting) semuanya di kisaran 0,64–0,67, dan tuning serta ensemble hanya menambah sekitar 0,006. Dugaan kami, itu batas informasi di data, karena kelas Stabil tumpang tindih dengan dua kelas lain. Untuk naik, perlu data tambahan seperti riwayat omzet. |

---

## Simulasi tanya jawab dengan dewan juri

**Cara memakai:** baca bersama, lalu latihan dengan peran. Satu orang jadi juri dan membacakan pertanyaan tanpa melihat
jawaban. Penjawab menjawab maksimal 30 detik, lalu bandingkan dengan jawaban contoh. Pertanyaan diacak urutannya,
karena juri sungguhan tidak akan bertanya per babak.

**Tiga tipe juri (dipakai di simulasi):**
- **Juri A, akademisi statistik/ML.** Menggali metode, validasi, dan kebocoran data.
- **Juri B, praktisi pemda/kebijakan.** Menggali manfaat, penggunaan nyata, dan risiko keputusan.
- **Juri C, engineer/data scientist industri.** Menggali kualitas kode, reproduksibilitas, dan keputusan teknis.

**Pola jawaban (3 langkah):** (1) jawab langsung dalam satu kalimat, (2) beri satu angka atau alasan, (3) berhenti.
Kalau tidak tahu atau belum diuji, **katakan terus terang**, lalu sebutkan apa yang akan dilakukan.

---

### Ronde 1: pertanyaan pembuka (mudah)

**Juri B:** "Singkatnya, apa yang kalian hasilkan, dan apa gunanya bagi pemerintah daerah?"
> **Penjawab: Farrel.** "Kami membuat model yang memprediksi apakah sebuah UMKM Menurun, Stabil, atau Tumbuh, dengan
> Macro F1 0,666 pada data holdout. Gunanya untuk menentukan siapa yang didampingi lebih dulu. Kalau pemda mendampingi 20%
> UMKM dengan skor risiko tertinggi, 75% di antaranya memang Menurun, padahal peluang kalau memilih acak hanya 27%."

*Kenapa jawaban ini baik: hasil, angka, dan manfaat muncul dalam tiga kalimat.*

**Juri A:** "Apakah 0,666 itu bagus?"
> **Penjawab: Frenaldy.** "Kami melihatnya dari tiga pembanding. Tebakan acak memberi Macro F1 sekitar 0,33, dan model
> yang selalu menjawab 'Stabil' hanya 0,20. Ketujuh model yang kami uji berada di kisaran 0,64 sampai 0,67, jadi 0,666
> ada di ujung atas. Yang lebih penting, skor holdout dekat dengan CV 0,672, sehingga angkanya bisa dipercaya."

*Catatan: kalau juri meminta pembanding eksternal, jujur bahwa kalian tidak punya skor lain di data ini.*

---

### Ronde 2: validasi dan kebocoran data (Juri A)

**Juri A:** "Bagaimana kalian membuktikan tidak ada kebocoran data? Dalam lomba seperti ini hal itu sering terjadi."
> **Penjawab: Frenaldy.** "Ada empat penjagaan. Pertama, split 80:20 kami lakukan paling awal, sebelum eksplorasi apa
> pun. Kedua, imputasi, scaling, dan encoding ada di dalam sklearn Pipeline, jadi dihitung ulang dari fold latih saja.
> Ketiga, tuning dan pemilihan model hanya memakai CV di train. Keempat, holdout dievaluasi satu kali. Kodenya ada di
> notebook dan bisa diperiksa."
> **Tambahan: Mitra.** "Kami juga memeriksa bahwa 1.400 ID holdout sama persis dengan sample submission."

**Juri A:** "Di holdout, Ordinal Logit sendirian skornya 0,671, lebih tinggi dari ensemble kalian 0,666. Kenapa tidak
memakai Ordinal Logit saja?"
> **Penjawab: Frenaldy.** "Karena model dipilih dari CV, bukan dari holdout. Di CV, ensemble unggul: 0,672 melawan
> 0,665 untuk Ordinal Logit, dan hasil itu konsisten di tiga seed. Kalau kami berganti model setelah melihat holdout,
> holdout berhenti menjadi data uji yang bersih, dan itu melanggar aturan lomba. Selisih 0,005 juga masih lebih kecil
> dari variasi antar-fold, yaitu sekitar 0,01, jadi tidak cukup untuk menyimpulkan bahwa Ordinal Logit lebih baik."

*Ini pertanyaan jebakan. Jangan membela dengan "ensemble pasti lebih bagus". Pegang prinsip: keputusan dari CV.*

**Juri A:** "CatBoost sendirian di holdout hanya 0,643. Bukankah itu tanda ensemble kalian beruntung?"
> **Penjawab: Frenaldy.** "CatBoost memang paling bervariasi: simpangan antar-fold-nya 0,015, paling besar di antara
> model kami, sehingga skor di satu sampel holdout bisa naik atau turun. Karena itu kami tidak memilih berdasarkan satu
> angka holdout. Ensemble menggabungkan CatBoost yang fleksibel dengan Ordinal Logit yang stabil, dan hasilnya 0,666 di
> holdout serta 0,672 di CV. Jadi ensemble berfungsi sebagai penstabil."

**Juri A:** "Dengan 1.400 sampel, berapa tingkat ketidakpastian skor 0,666?"
> **Penjawab: Frenaldy.** "Kami belum menghitung interval kepercayaan secara formal, misalnya dengan bootstrap. Dari
> variasi antar-fold, kira-kira ±0,01. Artinya selisih sekitar 0,005 antar-model tidak bisa kami klaim sebagai beda
> yang nyata. Kalau diberi waktu, bootstrap pada prediksi holdout adalah langkah berikutnya."

*Jawaban jujur seperti ini lebih dihargai daripada mengarang angka.*

---

### Ronde 3: data dan metrik (Juri A dan C)

**Juri C:** "Kolom kosong hampir 30% baris. Kenapa memakai IterativeImputer yang rumit, bukan median?"
> **Penjawab: Mitra.** "Karena fitur terkuat, literasi digital, kosong 6,4%. Median memberi satu angka yang sama ke
> semua baris, sedangkan IterativeImputer memperkirakannya dari fitur lain. Dalam uji kami selisih skornya kecil, kurang
> dari 0,002, jadi bukan faktor penentu. Kami tetap memilihnya karena lebih masuk akal, dan kami tambahkan penanda
> 'tadinya kosong' untuk berjaga-jaga."

**Juri C:** "Apakah nilai kosongnya acak? Kalau tidak, imputasi bisa membias."
> **Penjawab: Mitra.** "Kami cek: pada baris yang kolomnya kosong, proporsi kelasnya tetap sekitar 27/43/30, sama
> dengan data keseluruhan. Jadi kekosongan tidak berhubungan dengan kelas. Satu pengecualian kecil: kolom Kualitas
> Internet yang kosong sedikit lebih banyak Menurun (32%), tetapi selisihnya kecil dan baris yang terlibat sedikit."

**Juri A:** "Omzet maksimum 1,28 miliar padahal mediannya 13,8 juta. Kenapa tidak dibuang saja sebagai outlier?"
> **Penjawab: Mitra.** "Nilai itu masih mungkin untuk usaha besar, dan datanya tidak negatif atau di luar rentang
> logis. Menghapusnya berarti membuang informasi. Kami memakai log1p supaya nilai ekstrem tidak mendominasi model,
> tanpa kehilangan satu baris pun."

**Juri B:** "Kenapa Macro F1, bukan akurasi?"
> **Penjawab: Mitra.** "Kelasnya tidak seimbang. Model yang selalu menjawab 'Stabil' mendapat akurasi 43%, tetapi
> Macro F1-nya hanya 0,20. Macro F1 menghitung rata-rata F1 tiap kelas, sehingga model dipaksa baik pada kelas
> Menurun, yang justru paling penting bagi pemda. Metrik ini juga yang ditetapkan panitia."

---

### Ronde 4: pilihan model (Juri A dan C)

**Juri C:** "Logistic Regression yang sederhana skornya 0,667, setara dengan CatBoost yang di-tuning. Lalu kenapa
memakai ensemble yang lebih rumit?"
> **Penjawab: Frenaldy.** "Pertanyaan yang kami tanyakan sendiri. Memang selisih model tunggal hanya sekitar 0,003, dan
> itu lebih kecil dari noise antar-fold. Karena itu kami menguji ensemble dengan tiga seed berbeda, dan ensemble
> konsisten di atas: rata-rata 0,672 melawan 0,665 untuk Ordinal dan 0,668 untuk CatBoost. Peningkatannya kecil, tetapi
> konsisten. Kalau pemda mau yang paling sederhana, Ordinal Logit sendirian sudah cukup dan paling mudah dijelaskan."

*Jawaban yang mengakui kelemahan sambil memberi bukti justru terlihat paling meyakinkan.*

**Juri A:** "Apa itu Ordinal Logit, dan kenapa kalian menulisnya sendiri?"
> **Penjawab: Frenaldy.** "Model ini memberi satu skor pertumbuhan pada setiap UMKM, lalu dua ambang memotongnya:
> di bawah ambang pertama Menurun, di antara keduanya Stabil, di atas ambang kedua Tumbuh. Cocok karena kelasnya
> berurutan. Sklearn belum menyediakannya, jadi kami menulisnya sendiri dengan proportional odds."

**Juri A:** "Apakah asumsi proportional odds-nya kalian uji?"
> **Penjawab: Frenaldy.** "Belum kami uji secara formal. Bukti tidak langsungnya, Ordinal Logit mendapat 0,665, setara
> dengan Logistic Regression biasa yang tidak memakai asumsi itu (0,667). Artinya asumsi tersebut tidak merugikan
> prediksi. Pengujian formal, misalnya uji Brant, bisa menjadi langkah lanjutan."

**Juri C:** "Kenapa tidak mencoba deep learning?"
> **Penjawab: Frenaldy.** "Datanya tabular dengan hanya 5.600 baris latih. Pada data seperti itu deep learning rawan
> overfit dan biasanya tidak mengalahkan boosting. Modelnya juga sulit dijelaskan ke pemda. Kami memilih lebih banyak
> waktu untuk validasi yang benar daripada menambah jenis model."

*Jangan bilang "sudah dicoba". Neural network memang tidak dicoba, hanya 7 model yang ada di notebook.*

**Juri C:** "Tuning Optuna-nya mana? Di notebook saya lihat `RUN_OPTUNA = False`."
> **Penjawab: Frenaldy.** "Benar. Parameter terbaik diambil dari run Optuna sebelumnya dan disimpan di notebook,
> supaya notebook bisa dijalankan cepat oleh juri. Kalau `RUN_OPTUNA` diganti `True`, pencariannya diulang. Objektifnya
> Macro F1 OOF di 5-fold, hanya di data latih."

---

### Ronde 5: dampak dan kebijakan (Juri B)

**Juri B:** "Model kalian salah pada 41% UMKM yang sebenarnya Menurun. Itu hampir separuh. Apakah layak dipakai?"
> **Penjawab: Farrel.** "Kami tidak menutupinya. Dari semua UMKM yang benar-benar Menurun, 57% terdeteksi dengan benar.
> Namun ketika model menyebut sebuah UMKM 'Menurun', tebakannya benar 74%. Karena itu kami menyarankan pemda tidak
> memakai label keras, tetapi skor peluang untuk mengurutkan. Dengan cara itu, kalau pemda mendampingi 20% teratas,
> 75% sasaran memang Menurun. Jadi model ini alat skrining untuk menentukan prioritas, bukan penentu tunggal."

**Juri B:** "Kenapa 20%? Bagaimana kalau anggaran kami hanya cukup untuk 5%?"
> **Penjawab: Farrel.** "20% hanya contoh. Karena modelnya menghasilkan skor peluang, pemda bebas menentukan batasnya
> sesuai anggaran. Dengan batas yang lebih kecil, ketepatannya biasanya lebih tinggi, karena yang diambil adalah
> UMKM dengan skor paling tinggi."

*Kalimat terakhir adalah dugaan yang masuk akal, tetapi belum dihitung. Kalau ada waktu sebelum lomba, hitung ketepatan di 5% dan 10% dari output notebook agar bisa menyebut angka.*

**Juri B:** "Literasi digital paling berpengaruh. Jadi kalau pemda memberi pelatihan literasi digital, UMKM pasti tumbuh?"
> **Penjawab: Farrel.** "Belum tentu, dan kami tidak mengklaim sebab-akibat. Model ini menunjukkan hubungan: UMKM
> yang literasinya tinggi cenderung Tumbuh. Bisa saja usaha yang sudah maju memang lebih rajin belajar digital. Untuk
> membuktikan efek pelatihan, pemda perlu uji coba terkontrol, misalnya membandingkan UMKM yang dilatih dengan yang
> belum. Rekomendasi kami adalah titik awal yang masuk akal, bukan kepastian."

**Juri B:** "Modal awal ternyata berpengaruh negatif. Apakah kami sebaiknya tidak memberi modal?"
> **Penjawab: Farrel.** "Jangan disimpulkan begitu. Koefisiennya kecil (−0,21) dan dihitung dengan faktor lain
> dianggap sama. Artinya, pada tingkat literasi dan aktivitas digital yang sama, modal besar tidak memberi keunggulan.
> Ini hubungan statistik pada data sintetis, bukan alasan untuk menghentikan bantuan modal."

**Juri B:** "Bagaimana model ini dipakai setiap hari, dan apa yang perlu disiapkan?"
> **Penjawab: Farrel.** "Pemda cukup menyiapkan data UMKM dengan kolom yang sama, misalnya hasil pendataan. Model
> menghitung peluang Menurun, lalu daftar diurutkan. Dua syarat: data baru diperiksa kualitasnya, seperti nilai kosong
> dan penulisan nama daerah, dan model dievaluasi berkala dengan data terbaru supaya tidak usang."

---

### Ronde 6: pertanyaan penutup dan jebakan

**Juri A:** "Datanya sintetis. Kenapa hasil kalian layak dipercaya di dunia nyata?"
> **Penjawab: Farrel.** "Kami tidak mengklaim hasil ini berlaku langsung di dunia nyata. Yang bisa kami pastikan,
> metodenya benar: bebas kebocoran, divalidasi dengan benar, dan jujur soal keterbatasan. Metode yang sama bisa
> dilatih ulang pada data pendataan UMKM sungguhan, lalu divalidasi di lapangan sebelum dipakai untuk kebijakan."

**Juri C:** "Skor kalian tampak mentok di sekitar 0,67. Apa dugaan kalian?"
> **Penjawab: Frenaldy.** "Tujuh model dari keluarga berbeda, yaitu linear, ordinal, random forest, dan empat jenis
> boosting, semuanya berada di 0,64 sampai 0,67, dan tuning serta ensemble hanya menambah sekitar 0,006. Dugaan kami,
> itu batas informasi di fitur yang ada, karena kelas Stabil tumpang tindih dengan dua kelas lain. Untuk naik lagi,
> kemungkinan perlu data tambahan, misalnya riwayat omzet beberapa bulan."

**Juri C:** "Apa yang akan kalian lakukan kalau punya satu minggu lagi?"
> **Penjawab: Frenaldy.** "Tiga hal. Pertama, bootstrap pada holdout untuk interval kepercayaan skor. Kedua, uji
> kalibrasi probabilitas supaya skor peluang bisa dibaca sebagai persentase. Ketiga, uji formal asumsi proportional
> odds. Di sisi data, kami akan meminta fitur riwayat omzet."

**Juri B:** "Kalau harus memilih satu pesan untuk kami ingat, apa?"
> **Penjawab: Farrel.** "Melek digital adalah kunci UMKM tumbuh. Dan modelnya bisa membantu pemda menemukan UMKM
> berisiko Menurun lebih awal dengan anggaran yang lebih tepat sasaran."

---

### Pertanyaan yang belum pernah kalian uji (siapkan jawaban jujur)

| Kemungkinan pertanyaan | Jawaban jujur yang aman |
|---|---|
| "Apakah probabilitasnya terkalibrasi?" | "Belum kami uji. Untuk pengurutan prioritas itu tidak masalah, tetapi untuk dibaca sebagai persentase perlu kalibrasi lebih dulu." |
| "Apakah model adil antar-kabupaten?" | "Belum kami analisis per kabupaten. Kab/kota ada sebagai fitur, tetapi performa per daerah belum kami pisahkan. Itu langkah berikutnya sebelum dipakai untuk kebijakan." |
| "Apakah sudah dicoba SMOTE atau oversampling?" | "Belum. Kami mencoba class_weight dan skornya turun menjadi 0,647. Kami tidak memakai SMOTE karena kelasnya hanya sedikit tidak seimbang." |
| "Berapa interval kepercayaan 0,666?" | "Belum dihitung. Kira-kira ±0,01 dari variasi antar-fold. Bootstrap adalah langkah lanjutan." |
| "Apakah sudah dicoba neural network / SVM / stacking?" | "Belum. Kami fokus pada tujuh model yang ada di notebook, yang mencakup linear, ordinal, bagging, dan boosting." |

> **Catatan untuk tim sebelum latihan:** semua jawaban di atas memakai angka dari output notebook
> `final-asap-karhutla.ipynb`. Dua hal bisa dihitung ulang kalau ada waktu: (1) ketepatan skrining di 5% dan 10%
> teratas, (2) interval bootstrap untuk 0,666. Kedua angka itu akan membuat jawaban lebih kuat.

---

### Tips untuk semua
- **Akui keterbatasan dengan tenang.** Juri cenderung menghargai kejujuran daripada klaim yang berlebihan.
- **Untuk setiap angka, jelaskan artinya.** Contoh: "0,666, dekat dengan CV, artinya tidak overfit."
- **Latihan sekali dengan timer.** Kalau lewat dari 8 menit, potong lebih dulu detail bobot ensemble (slide 7) dan
  penjelasan SHAP (slide 9), karena keduanya bisa dijelaskan lagi saat tanya jawab.
