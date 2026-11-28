# Draf Proposal BROVER untuk Hackathon Deep Tech UNJ 2026

> **Status draf:** berkas ini dibangun dari `sumber/PROPOSAL_SOURCE.md` dengan `python3 09_Proposal/sumber/build_proposal.py`; ubah sumbernya lalu bangun ulang agar nomor sitasi tetap urut. Isi proposal mengikuti urutan template resmi panitia. Data pribadi seperti NIM, NIP, NIK, nomor HP, email, dan tanda tangan tidak ditulis di repositori publik; semuanya diisi pada salinan docx di luar repositori. Hitungan kata per bagian ada di akhir dokumen.

---

## Sampul

**Judul Inovasi:** BROVER: Sistem Inspeksi Multisensor Berbasis AI dan *Edge-Cloud* untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler

**Bidang Challenge:** D-FARM UNJ, *Focus Challenge* Smart Poultry Production

**Nama Tim Inovator:** Asprak

- **Ketua Tim:** M. Hikari Reiziq Rakhmadinta
- **Anggota Tim 1:** Ahmad Syauqi Reza
- **Anggota Tim 2:** Arya Bisma Putra Refman
- **Anggota Tim 3:** Aditya Reza Daffansyah
- **Anggota Tim 4:** Dr. drh. Atin Supiyani, M.Si.

**Institusi:** Institut Teknologi Sepuluh Nopember dan Universitas Negeri Jakarta

**Tahun 2026**

---

## Lembar Pengesahan

| Isian | Keterangan |
| :--- | :--- |
| Judul Inovasi | BROVER: Sistem Inspeksi Multisensor Berbasis AI dan *Edge-Cloud* untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler |
| Kategori Focus Challenge | D-FARM UNJ, Smart Poultry Production |
| Ketua Tim, Nama Lengkap | M. Hikari Reiziq Rakhmadinta |
| Ketua Tim, NIM, Prodi, Fakultas, Instansi, Pekerjaan, No. HP/WA, Email | Diisi pada salinan docx di luar repositori |
| Anggota Tim 1 | Ahmad Syauqi Reza, Mahasiswa ITS |
| Anggota Tim 2 | Arya Bisma Putra Refman, Mahasiswa ITS |
| Anggota Tim 3 | Aditya Reza Daffansyah, Mahasiswa ITS |
| Anggota Tim 4 | Dr. drh. Atin Supiyani, M.Si., Dosen UNJ |

Tempat, tanggal, nama pihak yang mengetahui, dan tanda tangan diisi pada salinan docx.

---

## 1. Executive Summary

<!-- WORDS:es -->
BROVER adalah sistem inspeksi multisensor untuk kandang ayam broiler. Sistem ini memantau suhu, kelembapan, dan tren amonia setinggi ayam, menskrining tanda penyakit pencernaan pada feses dengan *computer vision*, lalu meneruskan bukti yang rapi ke dokter hewan. BROVER tidak mendiagnosis penyakit.

**Latar belakang.** Populasi broiler Indonesia mencapai 3,32 miliar ekor per tahun [@bps], dan sekitar 40 persen pasokannya berasal dari peternak kecil dan menengah yang sebagian besar masih memakai kandang terbuka dengan pengawasan manual [@sumiati]. Penyakit klinis broiler didominasi CRD, colibacillosis, dan koksidiosis [@medion], sering muncul sebagai koinfeksi yang hanya bisa dipilah lewat laboratorium [@hartady], sementara keputusan antibiotik di peternakan mandiri hampir selalu diambil tanpa dokter hewan [@sunandar]. Di Jawa Barat, 62 persen titik ukur di 14 farm berada pada zona THI *severe discomfort* dengan RH rerata 81,9 persen [@wilcox], dan amonia 50 sampai 75 ppm menurunkan bobot akhir broiler 6 sampai 9 persen [@miles]. Per Oktober 2026 harga ayam hidup di kandang berada di bawah biaya produksi peternak [@detik_okt], sehingga solusi harus murah dan dibayar per siklus.

**Tujuan.** Membantu anak kandang atau ABK dan peternak memeriksa feses dan kondisi udara setiap hari secara tercatat, menemukan yang menyimpang dari standar umur, lalu meneruskan bukti ke dokter hewan.

**Solusi *deeptech*.** Pertama, `Rover Inspeksi` dikendalikan lewat web di Wi-Fi lokal, berhenti di titik zona tetap dua kali sehari, dan memotret feses dengan kamera pada servo dua posisi dan lampu LED yang seragam. Kedua, sensor SHT31 dan SEN0567 di tiang setinggi ayam mengukur udara; saat tidak berkeliling, rover parkir di dok dan mencatat udara setiap menit. Ketiga, model CV feses berlisensi Apache-2.0 dikuantisasi INT8 dan berjalan di *edge* Orange Pi 3B, sehingga inti sistem tetap berjalan tanpa internet. Keempat, dasbor web menampilkan standar umur Cobb 500 dan Ross 308, tren deplesi, pakan, dan air, triase tiga tombol, serta laporan satu klik ke dokter hewan.

**Keunggulan dan *novelty*.** Kebaruan BROVER ada pada integrasi untuk kandang Indonesia: foto feses dengan sudut dan cahaya seragam di titik zona yang sama setiap hari, udara setinggi ayam per zona dengan garis dasar kontinu di dok, evaluasi otomatis terhadap standar umur, dan alur verifikasi dokter hewan. Biayanya jauh di bawah robot impor seperti Octopus XO yang dijual 20 sampai 34 ribu euro [@octopus]. BROVER Saku berbasis foto HP seharga Rp75 ribu per siklus melayani peternak kecil, sedangkan BROVER Kandang dengan rover per kandang seharga Rp750 ribu per siklus atau Pembelian Unit Rp11,5 juta melayani peternak menengah dan besar. Biaya paket tertutup bila 21 sampai 34 ekor ayam terselamatkan per siklus untuk BROVER Kandang, atau 2,1 sampai 3,4 ekor untuk BROVER Saku.

**Target hasil akhir.** Pada akhir *bootcamp* Februari 2027: purwarupa terintegrasi yang didemonstrasikan di lingkungan relevan dengan target TKT 6, data uji lokal feses broiler berlabel dokter hewan, KPI terukur, dan kesepakatan uji coba tertulis dengan Dinas Pangan dan Pertanian Kota Cimahi dan peternakan mitra. Pada akhir program Agustus 2027: uji lapangan satu sampai dua siklus dengan target TKT 7, evaluasi efek terhadap deplesi dan FCR, dan draf HKI.
<!-- /WORDS -->

---

## 2. Substansi Inovasi

### 2.1. Deskripsi Permasalahan dan Target Pengguna

<!-- WORDS:s21 -->
**Rumusan masalah.**
1. Bagaimana membantu ABK di kandang terbuka maupun tertutup memeriksa feses dan udara setiap hari secara tercatat, lalu meneruskan temuan ke dokter hewan tanpa mengklaim diagnosis?
2. Seberapa akurat skrining feses broiler di atas sekam terhadap label dokter hewan dan hitungan OPG koksidiosis, dan apakah akurasi foto rover berbeda dengan foto HP?
3. Apakah pengukuran udara setinggi ayam per zona dan mode stasiun di dok dapat berjalan tanpa internet dengan biaya yang tertutup oleh penyelamatan beberapa puluh ekor ayam per siklus?

Dampaknya nyata: margin kotor normal peternakan broiler kecil di Jawa Barat sekitar Rp5,28 juta per siklus [@pramu], sehingga kematian tambahan sekitar 150 sampai 240 ekor sudah menghapus margin satu siklus.

**Calon pengguna.**

| Pengguna | Kebutuhan | Paket |
| :--- | :--- | :--- |
| Peternak kecil 3.000 sampai 5.000 ekor, umumnya kandang terbuka | Murah dan tanpa perangkat | BROVER Saku |
| Peternak menengah dan besar mulai 10.000 ekor | Data per zona yang tetap tercatat tanpa internet | BROVER Kandang |
| Mitra pembangun kandang seperti PT Zara Propertifarm Indonesia, yang peta jalannya menyebut AI dan IoT untuk pemantauan kesehatan ayam | Fitur pemantauan yang dipaketkan bersama kandang | Pembelian Unit |
| Dokter hewan, TSO, dan Dinas Pangan dan Pertanian Kota Cimahi | Laporan dengan bukti yang rapi | Penerima laporan |
<!-- /WORDS -->

### 2.2. Solusi dan Teknologi

<!-- WORDS:s22 -->
**Deskripsi solusi.** BROVER terdiri atas `Rover Inspeksi`, sensor udara di tiang setinggi ayam, dok di dalam kandang, model CV feses, dan dasbor web. Rover berhenti di titik zona tetap dua kali sehari, pagi dan pukul 15.00 sampai 16.00, mulai hari ke-7 sampai panen dengan kecepatan 0,07 sampai 0,1 m/s. Robot bergerak serupa sudah diuji sepanjang siklus pada broiler komersial [@dennis]. Di luar putaran dan pada hari 0 sampai 6, rover parkir di dok sebagai stasiun pencatat udara.

**Komponen *deeptech*.**

| Komponen | Isi | Alasan |
| :--- | :--- | :--- |
| *Computer vision* di *edge* | Detektor feses Apache-2.0, INT8 di NPU Orange Pi 3B 0,8 TOPS [@orangepi] | Tetap berjalan saat internet mati; lisensi memungkinkan produk dijual |
| IoT dan *embedded system* | ESP32 untuk gerak dan rem darurat otomatis 500 ms; sensor SHT31 dan SEN0567 | Kendali *real-time* terpisah dari komputer AI |
| Robotika lapangan | Rover 4WD, servo kamera dua posisi, dok pengisian | Foto feses seragam dan udara di banyak zona dengan satu set sensor |
| *Edge-cloud* | SQLite di rover, sinkronisasi ke server, PWA Next.js | Data tetap tersimpan saat sinyal putus |

**Spesifikasi dan keunggulan dibanding metode konvensional.**

| Aspek | Cara Konvensional | BROVER |
| :--- | :--- | :--- |
| Pengamatan feses | Dilihat sekilas saat berkeliling, tidak tercatat | Foto berstandar per zona setiap hari, ditandai CV, dan diarsipkan |
| Udara | Termometer di satu titik dinding | Suhu, RH, dan tren amonia setinggi ayam per zona, sesuai anjuran sensor setinggi ayam [@cobb] |
| Standar umur | Tabel kertas | Evaluasi otomatis terhadap Cobb 500 dan Ross 308 [@cobb] [@ross] |
| Laporan | Foto lewat pesan singkat tanpa konteks | Paket bukti satu klik berisi foto, grafik, dan ceklis |
| Biaya | Robot impor 20 sampai 34 ribu euro [@octopus] | Rp75 ribu atau Rp750 ribu per siklus |

**Batasan.** SEN0567 adalah sensor kualitatif [@dfrobot], sehingga amonia ditampilkan sebagai tren dan dikalibrasi terhadap alat acuan saat pilot. Akurasi model dapat turun pada foto dari sumber berbeda, misalnya dari 0,91 menjadi 0,69 pada studi citra feses unggas [@chidzi]. Karena itu akurasi dilaporkan terpisah untuk foto rover dan foto HP, dan BROVER Saku baru dirilis setelah akurasi foto HP terukur. Kata *lebih cepat* tidak dipakai sebelum selisih waktu peringatan terhadap konfirmasi dokter hewan diukur saat pilot.
<!-- /WORDS -->

### 2.3. Arsitektur dan Cara Kerja Prototype

![Cara kerja sistem BROVER](../06_Project_Concept_BROVER/assets/03_arsitektur_sistem_brover.png)

*Gambar 1. Arsitektur dan cara kerja BROVER. Sumber: rancangan Tim Asprak.*

<!-- WORDS:s23 -->
**Alur kerja.**
1. **Ambil data:** rover memotret feses dan mengukur udara di titik zona; pada BROVER Saku, peternak memotret feses dengan HP.
2. **Olah:** model CV feses berjalan di Orange Pi 3B untuk BROVER Kandang dan di server untuk BROVER Saku; data udara dibandingkan dengan standar umur.
3. **Tampilkan:** dasbor menyajikan peringatan, tren harian, dan triase tiga tombol.
4. **Tindak lanjut:** ABK memeriksa zona, dan laporan satu klik dikirim ke dokter hewan hanya atas persetujuan peternak.

**Status kesiapan teknis** mengacu pada Permenristekdikti Nomor 42 Tahun 2016 [@permen].

| Subsistem | TKT Saat Ini | Akhir *Bootcamp* | Akhir Program |
| :--- | :-: | :-: | :-: |
| Gerak, kendali web, rem darurat; rover Tahap 1 sudah lulus uji | 4 | 6 | 7 |
| Dasbor web; versi awal sudah berjalan | 4 | 6 | 7 |
| Sensor udara dan mode stasiun | 3 | 5 | 7 |
| CV feses; model belum dilatih | 3 | 5 | 6 sampai 7 |
| **Sistem utuh** | **3** | **6** | **7** |
<!-- /WORDS -->

### 2.4. Potensi Pasar, Model Bisnis, dan Rencana Hilirisasi

<!-- WORDS:s24 -->
**Analisis pasar.** Jawa Barat memproduksi 765,74 juta ekor broiler per tahun [@bps]. Target awal adalah peternak binaan Dinas Pangan dan Pertanian Kota Cimahi, peternakan mitra pilot, dan 6 farm mitra PT Zara di Bogor dengan 85.000 ekor. Tagihan dibayar setelah panen karena RHPP kemitraan terbit 3 sampai 7 hari setelah panen [@amam].

**Titik impas peternak.** Satu ekor ayam terselamatkan bernilai Rp22.100 sampai Rp36.400, yaitu harga ayam hidup [@detik_jul] [@perbadan] dikurangi sisa pakan pada FCR 1,61 [@zulfan] dan harga pakan GPMT [@gpmt]. BROVER Kandang impas pada 21 sampai 34 ekor per siklus atau perbaikan FCR sekitar 0,004 pada kandang 10.000 ekor.

**Biaya tim.** Kunjungan dihitung dari UMK Kota Cimahi [@umk] per jam [@pp35] dan umur alat 4 tahun [@pmk], sehingga modal unit kembali dalam 9,7 sampai 13,5 siklus. Pembelian Unit berada di atas batas bawah biaya Rp8,5 sampai 9,4 juta, dan cicilan KUR [@kur] per siklusnya lebih rendah daripada langganan.

**Proyeksi.** Tahun 2027 dua unit pilot; 2028 delapan sampai sebelas unit bila LoI PT Zara terwujud; 2029 sepuluh sampai lima belas unit agar tim impas, hanya 0,29 persen produksi Jawa Barat [@rogers].

**Pilot.** Izin foto Januari 2027, kesepakatan tertulis Februari 2027, dan pilot satu sampai dua siklus Mei sampai Agustus 2027. Deplesi dan FCR dibandingkan dengan RHPP 3 sampai 6 siklus sebelumnya.
<!-- /WORDS -->

---

## 3. Business Model Canvas

![Business Model Canvas BROVER](../06_Project_Concept_BROVER/assets/07_business_model_canvas_brover.png)

*Gambar 2. Business Model Canvas BROVER. Sumber: BPS 2025, paparan PT Zara dan PT Edura, dan riset harga 29 November 2026; olahan Tim Asprak.*

| Blok | Isi Singkat |
| :--- | :--- |
| *Customer Segments* | Peternak kecil untuk BROVER Saku; peternak menengah dan besar untuk BROVER Kandang; mitra pembangun kandang untuk Pembelian Unit; dokter hewan, TSO, dan Dinas sebagai penerima laporan |
| *Value Propositions* | Skrining feses dari foto rover atau HP, udara setinggi ayam terhadap standar umur, catatan harian dan triase tiga tombol, laporan satu klik ke dokter hewan, dibayar setelah panen |
| *Channels* | Uji lapangan bersama Dinas Pangan dan Pertanian Kota Cimahi, *bundling* bersama pembangun kandang, TSO, koperasi, dan komunitas peternak *online* |
| *Customer Relationships* | Pendampingan pemasangan dok, grup WhatsApp dukungan, kunjungan perawatan per siklus, pembaruan model |
| *Revenue Streams* | BROVER Saku Rp75.000 per siklus; BROVER Kandang Rp750.000 per siklus dengan kontrak minimal 6 siklus; Pembelian Unit Rp11,5 juta termasuk *cloud* 6 siklus pertama |
| *Key Resources* | Tim empat mahasiswa TI ITS dan satu dokter hewan UNJ, model CV feses dan data uji lokal, desain *carrier PCB*, armada unit, server |
| *Key Activities* | Perakitan dan QC unit, pelatihan model, kunjungan perawatan, protokol pemindahan unit, pilot |
| *Key Partners* | PT Zara Propertifarm Indonesia, PT Edura Cipta Gemilang untuk dukungan *in-kind*, Biologi UNJ, Dinas Pangan dan Pertanian Kota Cimahi, dokter hewan, pemasok lokal |
| *Cost Structure* | HPP unit Rp8,18 juta eceran atau sekitar Rp6,71 juta grosir; biaya variabel Rp59.000 sampai 142.900 per siklus dari kunjungan berbasis UMK, BBM, bagian server, dan cadangan sensor; biaya pilot dan HKI |

Unit hanya melayani satu kandang selama kontrak. Bila dipindahkan, unit menjalani protokol pembersihan dan disinfeksi delapan langkah yang mengacu pada WOAH Bab 6.5 [@woah].

---

## 4. Rencana Kerja

### 4.1. Jadwal Pengembangan Purwarupa

Masa *bootcamp* dan *prototyping* berlangsung Desember 2026 sampai Februari 2027. Kolom Mg1 sampai Mg12 adalah minggu ke-1 sampai ke-12.

| No | Kegiatan | Penanggung Jawab | Mg1 | Mg2 | Mg3 | Mg4 | Mg5 | Mg6 | Mg7 | Mg8 | Mg9 | Mg10 | Mg11 | Mg12 |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | Pendampingan: 4 modul *bootcamp* dan mentoring 3 pilar | Seluruh tim | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| 2 | Rover Tahap 2: Raspberry Pi 4, kamera pada servo, LED, tiang sensor | Ahmad | ■ | ■ | ■ | | | | | | | | | |
| 3 | Firmware: sensor jarak, jadwal putaran, mode stasiun | Ahmad | | ■ | ■ | ■ | ■ | ■ | | | | | | |
| 4 | CV feses: latih detektor Apache-2.0, ekspor ONNX, uji di Raspberry Pi 4 | Arya | ■ | ■ | ■ | ■ | ■ | ■ | | | | | | |
| 5 | Dasbor: standar umur, catatan ABK, triase, laporan satu klik | Aditya | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | | |
| 6 | Mekanik Tahap 3: motor, driver, baterai, ban, casing, *carrier PCB* | Ahmad | | | ■ | ■ | ■ | ■ | ■ | ■ | | | | |
| 7 | Data uji lokal: foto rover dan HP berpasangan, label dokter hewan, OPG | Dr. drh. Atin, Arya | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | | |
| 8 | Migrasi Orange Pi 3B dan RKNN INT8 | Arya | | | | | | | ■ | ■ | ■ | ■ | | |
| 9 | Uji bak sekam lembap | Ahmad, Arya | | | | | | | | ■ | ■ | | | |
| 10 | Dok, mode stasiun, dan uji baterai minimal 3 jam | Ahmad | | | | | | | | | ■ | ■ | | |
| 11 | Kalibrasi SEN0567 terhadap alat acuan | Ahmad, Dr. drh. Atin | | | | | | | | | ■ | ■ | ■ | |
| 12 | Jalur server BROVER Saku | Arya, Aditya | | | | | | | | | | ■ | ■ | ■ |
| 13 | Integrasi, uji KPI, dan sesi pendek di kandang mitra | Seluruh tim | | | | | | | | | | ■ | ■ | ■ |
| 14 | *Pitch deck*, BMC final, video demo | Hikari, Aditya | | | | | | | | | | | ■ | ■ |
| 15 | Kesepakatan uji coba tertulis dengan Dinas dan peternakan mitra | Hikari, Dr. drh. Atin | | | | | | | | | ■ | ■ | ■ | ■ |

**Target akhir bulan:**
- **Desember 2026:** rover Tahap 2 dan model awal berjalan.
- **Januari 2027:** rover lolos uji bak sekam dan model berjalan di Orange Pi 3B.
- **Februari 2027:** purwarupa utuh siap demo dan kesepakatan uji coba tertulis dengan dua mitra.

### 4.2. Peta Jalan dan Target Kesiapterapan Teknologi

<!-- WORDS:s42 -->
**Target TKT.** Sistem utuh saat ini berada pada TKT 3, dengan subsistem gerak dan dasbor pada TKT 4. Targetnya TKT 6 pada akhir *bootcamp* Februari 2027, yaitu demonstrasi purwarupa di lingkungan relevan, dan TKT 7 pada akhir program Agustus 2027, yaitu demonstrasi di kandang mitra. Kenaikan dibuat bertahap karena uji di lingkungan relevan harus mendahului uji di lingkungan sebenarnya [@mankins], dan tinjauan atas 264 publikasi peternakan presisi unggas menunjukkan teknologi ini belum banyak menjadi produk komersial [@rowe].

| Milestone | Waktu | Indikator Keberhasilan Teknis |
| :--- | :--- | :--- |
| M1 | Akhir Desember 2026 | Servo kamera, sensor di tiang tampil di dasbor, model *baseline* berjalan di Raspberry Pi 4 |
| M2 | Akhir Januari 2027 | Rover melintasi bak sekam lembap tanpa kandas; model RKNN INT8 berjalan di Orange Pi 3B |
| M3 | Akhir Februari 2027 | Video FPV di bawah 400 ms; rem aktif paling lama 500 ms saat Wi-Fi putus; *runtime* minimal 3 jam; data dok minimal 95 persen lengkap; F1 pada data uji lokal dilaporkan per sumber foto dengan target 0,80; kesepakatan uji coba tertulis |
| M4 | Maret sampai April 2027 | Demo Day dan LoI adopsi saat Business Matching |
| M5 | Mei sampai Agustus 2027 | Pilot satu sampai dua siklus, laporan evaluasi efek, draf HKI |
<!-- /WORDS -->

### 4.3. Target Luaran dan Indikator Keberhasilan

| Jenis Luaran | Luaran | Indikator Keberhasilan | Waktu |
| :--- | :--- | :--- | :--- |
| Produk fisik | Purwarupa BROVER Kandang: rover, tiang sensor, dan dok | Lulus KPI keselamatan, *runtime* minimal 3 jam, uji bak sekam, dan sesi pendek di kandang | Februari 2027 |
| Produk digital | Dasbor PWA dan halaman kendali rover | Panel standar umur, tren harian, triase, dan laporan satu klik berjalan | Februari 2027 |
| Model AI | Detektor feses Apache-2.0 dalam format ONNX dan RKNN INT8 | F1 pada data uji lokal dilaporkan per sumber foto | Februari 2027 |
| Data | Data uji lokal feses broiler di atas sekam dengan label dokter hewan dan OPG | Jumlah sampel dan sebaran kelas dilaporkan | Februari 2027 |
| Dokumentasi | Laporan uji fungsi, spesifikasi teknis, SOP sanitasi, protokol pemindahan unit | Dokumen lengkap dan dipakai saat pilot | Februari sampai Maret 2027 |
| HKI | Draf hak cipta perangkat lunak dan desain *carrier PCB*, kajian paten sederhana | Draf diajukan | Mei sampai Agustus 2027 |
| Kesiapan adopsi | *Pitch deck*, BMC, kesepakatan uji coba tertulis, LoI adopsi | Dokumen bertanda tangan | Kesepakatan Februari 2027; LoI April 2027 |
| Pilot | Data satu sampai dua siklus penuh | Deplesi dan FCR dibandingkan dengan pembanding dan titik impas | Agustus 2027 |

---

## 4. Profil Tim

| No | Nama Anggota | Program Studi atau Keahlian | Peran dalam Tim |
| :-: | :--- | :--- | :--- |
| 1 | M. Hikari Reiziq Rakhmadinta, Ketua | Teknologi Informasi ITS; strategi produk, riset pengguna, model bisnis | *Hustler*: kemitraan Dinas dan peternak, BMC, harga paket, *pitching* |
| 2 | Ahmad Syauqi Reza, Anggota 1 | Teknologi Informasi ITS; *embedded system*, IoT, *edge*, *backend* | *Hacker*: firmware ESP32, sensor, dok dan mode stasiun, Wi-Fi lokal, *backend* Golang |
| 3 | Arya Bisma Putra Refman, Anggota 2 | Teknologi Informasi ITS; rekayasa perangkat lunak, AI dan ML | *Hacker*: CV feses, kuantisasi INT8, layanan inferensi BROVER Saku |
| 4 | Aditya Reza Daffansyah, Anggota 3 | Teknologi Informasi ITS; UI/UX dan desain produk | *Hipster*: dasbor PWA, alur pengguna, desain casing |
| 5 | Dr. drh. Atin Supiyani, M.Si., Anggota 4 | Biologi UNJ; fisiologi dan kesehatan hewan | Pakar domain veteriner: label data uji lokal, kamus gejala, aturan RH tropis, validasi klinis |

**Rekam jejak:** diisi setelah data prestasi, publikasi, dan proyek setiap anggota dikumpulkan.

**Komitmen:** kehadiran *bootcamp* dan mentoring minimal 80 persen, rapat sinkronisasi ITS dan UNJ setiap minggu, dan pembagian kerja lewat GitHub.

---

## 5. Lampiran

Portofolio ketua dan anggota tim dilampirkan pada salinan docx di luar repositori. Berkas wajib lain yang disiapkan terpisah:
- formulir pendaftaran;
- kartu identitas atau KTM;
- pakta integritas;
- tautan foto atau video purwarupa, yaitu rover Tahap 1 berjalan lewat web, uji rem darurat 500 ms, dan dasbor awal;
- hasil pengisian Katsinov.

---

## 6. Daftar Pustaka

<!-- REFS -->
