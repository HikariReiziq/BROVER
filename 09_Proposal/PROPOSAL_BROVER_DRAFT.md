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

BROVER adalah sistem inspeksi multisensor untuk kandang ayam broiler. Sistem ini memantau suhu, kelembapan, dan tren amonia kandang selama 24 jam, menskrining tanda penyakit pencernaan pada feses dengan *computer vision*, lalu meneruskan bukti yang rapi ke dokter hewan. BROVER tidak mendiagnosis penyakit.

**Latar belakang.** Populasi broiler Indonesia mencapai 3,32 miliar ekor per tahun [1], dan sekitar 40 persen pasokannya berasal dari peternak kecil dan menengah yang sebagian besar masih memakai kandang terbuka dengan pengawasan manual [2]. Penyakit klinis broiler didominasi CRD, colibacillosis, dan koksidiosis [3], sering muncul sebagai koinfeksi [4], sementara keputusan antibiotik di peternakan mandiri hampir selalu diambil tanpa dokter hewan [5]. Di Jawa Barat, 62 persen titik ukur di 14 farm berada pada zona THI *severe discomfort* dengan RH rerata 81,9 persen [6], dan amonia 50 sampai 75 ppm menurunkan bobot akhir broiler 6 sampai 9 persen [7]. Per Oktober 2026 harga ayam hidup di kandang berada di bawah biaya produksi peternak [8], sehingga solusi harus murah dan dibayar per siklus.

**Tujuan.** Membantu anak kandang atau ABK dan peternak memeriksa feses dan kondisi udara setiap hari secara tercatat, menemukan yang menyimpang dari standar umur, lalu meneruskan bukti ke dokter hewan.

**Solusi *deeptech*.** Pertama, `Rover Inspeksi` dikendalikan lewat web di Wi-Fi lokal, berkeliling tiga kali sehari, yaitu pagi, siang, dan sore, lalu memotret feses di titik zona tetap dengan kamera pada servo dua posisi dan lampu LED yang seragam. Kedua, sensor SHT31 dan SEN0567 di rover mencatat udara setiap menit selama 24 jam, baik saat rover parkir di dok maupun saat berkeliling. Ketiga, model CV feses berlisensi Apache-2.0 dikuantisasi INT8 dan berjalan di *edge* Orange Pi 3B, sehingga inti sistem tetap berjalan tanpa internet. Keempat, dasbor web menampilkan standar umur Cobb 500 dan Ross 308, tren deplesi, pakan, dan air, triase tiga tombol, serta laporan satu klik ke dokter hewan.

**Keunggulan dan *novelty*.** Kebaruan BROVER ada pada integrasi untuk kandang Indonesia: foto feses seragam di titik zona yang sama setiap hari, udara yang tercatat 24 jam, data uji lokal feses broiler di atas sekam yang belum tersedia di data publik [9], dan alur verifikasi dokter hewan. Biayanya jauh di bawah robot impor seperti Octopus XO yang dijual 20 sampai 34 ribu euro [10]. BROVER Saku berbasis foto HP seharga Rp75 ribu per siklus melayani peternak kecil, sedangkan BROVER Kandang dengan rover per kandang seharga Rp750 ribu per siklus atau Pembelian Unit Rp11,5 juta melayani peternak menengah dan besar. Biaya paket tertutup bila 21 sampai 34 ekor ayam terselamatkan per siklus untuk BROVER Kandang, atau 2,1 sampai 3,4 ekor untuk BROVER Saku.

**Target hasil akhir.** Pada akhir *bootcamp* Februari 2027: purwarupa terintegrasi yang didemonstrasikan di lingkungan relevan dengan target TKT 6, data uji lokal feses broiler berlabel dokter hewan, KPI terukur, dan kesepakatan uji coba tertulis dengan Dinas Pangan dan Pertanian Kota Cimahi dan peternakan mitra. Pada akhir program Agustus 2027: uji lapangan satu sampai dua siklus dengan target TKT 7, evaluasi efek terhadap deplesi dan FCR, dan draf HKI.

---

## 2. Substansi Inovasi

### 2.1. Deskripsi Permasalahan dan Target Pengguna

**Rumusan masalah.**
1. Bagaimana membantu ABK di kandang terbuka maupun tertutup memeriksa feses dan udara setiap hari secara tercatat, lalu meneruskan temuan ke dokter hewan tanpa mengklaim diagnosis?
2. Seberapa akurat skrining feses broiler di atas sekam terhadap label yang divalidasi dokter hewan, dan apakah akurasi foto rover berbeda dengan foto HP?
3. Apakah pencatatan udara 24 jam dapat berjalan tanpa internet dengan biaya yang tertutup oleh penyelamatan beberapa puluh ekor ayam per siklus?

Dampaknya nyata: margin kotor normal peternakan broiler kecil di Jawa Barat sekitar Rp5,28 juta per siklus [11], sehingga kematian tambahan sekitar 150 sampai 240 ekor sudah menghapus margin satu siklus.

**Calon pengguna.**

| Pengguna | Kebutuhan | Paket |
| :--- | :--- | :--- |
| Peternak kecil 3.000 sampai 5.000 ekor, umumnya kandang terbuka | Murah dan tanpa perangkat | BROVER Saku |
| Peternak menengah dan besar mulai 10.000 ekor | Data per zona yang tetap tercatat tanpa internet | BROVER Kandang |
| Mitra pembangun kandang seperti PT Zara Propertifarm Indonesia | Peta jalannya menyebut AI dan IoT untuk pemantauan kesehatan ayam dan FCR [12] | Pembelian Unit |
| Dokter hewan, TSO, dan Dinas Pangan dan Pertanian Kota Cimahi, yang membina kesehatan hewan lewat UPTD Puskeswan [13] | Laporan dengan bukti yang rapi | Penerima laporan |

### 2.2. Solusi dan Teknologi

**Deskripsi solusi.** BROVER terdiri atas `Rover Inspeksi`, sensor udara di rover, dok di dalam kandang, model CV feses, dan dasbor web. Sensor mencatat udara setiap menit selama 24 jam. Mulai hari ke-7, rover berkeliling tiga kali sehari, yaitu pagi, siang, dan sore, dengan jam yang diatur peternak dan notifikasi ke HP ABK. Robot bergerak serupa sudah diuji tiga kali sehari sepanjang siklus pada broiler komersial [14].

**Komponen *deeptech*.**

| Komponen | Isi | Alasan |
| :--- | :--- | :--- |
| *Computer vision* di *edge* | Detektor feses Apache-2.0, INT8 di NPU Orange Pi 3B 0,8 TOPS [15] | Tetap berjalan saat internet mati; lisensi memungkinkan produk dijual |
| IoT dan *embedded system* | ESP32 untuk gerak dan rem darurat otomatis 500 ms; sensor SHT31 dan SEN0567 | Kendali *real-time* terpisah dari komputer AI |
| Robotika lapangan | Rover 4WD, servo kamera dua posisi, dok pengisian | Foto feses seragam dan udara di banyak zona dengan satu set sensor |
| *Edge-cloud* | SQLite di rover, sinkronisasi ke server, PWA Next.js | Data tetap tersimpan saat sinyal putus |

**Spesifikasi dan keunggulan dibanding metode konvensional.**

| Aspek | Cara Konvensional | BROVER |
| :--- | :--- | :--- |
| Pengamatan feses | Dilihat sekilas saat berkeliling, tidak tercatat | Foto berstandar per zona setiap hari, ditandai CV, dan diarsipkan |
| Udara | Termometer di satu titik dinding, dibaca sesekali | Suhu, RH, dan tren amonia dicatat 24 jam |
| Standar umur | Tabel kertas | Evaluasi otomatis terhadap Cobb 500 dan Ross 308 [16, 17] |
| Laporan | Foto lewat pesan singkat | Paket bukti satu klik |

**Posisi terhadap solusi yang ada.**

| Solusi | Fungsi Menurut Sumber Resmi | Perbedaan BROVER |
| :--- | :--- | :--- |
| ChickenBoy [18] | Robot di rel atas ayam dengan kamera dan sensor iklim; harga tidak dicantumkan | Tanpa rel, dibayar per siklus |
| Octopus XO [10] | Robot penggaru sekam yang mencatat iklim; 20 sampai 34 ribu euro | Fokus skrining feses; Rp750 ribu per siklus |
| BroilerX dan Chickin [19] | Kontrol iklim IoT dan pencatatan harian | Skrining feses per zona tidak ditemukan di laman resminya |
| Henomaly [20] | Kamera tetap untuk CV feses | Akurasinya turun ke 74,6 sampai 78,2 persen pada data PCR |

**Kebaruan** ada pada integrasi untuk kandang Indonesia:
- foto feses seragam per zona dan udara 24 jam dalam satu alat;
- data uji lokal feses broiler di atas sekam dengan label yang divalidasi dokter hewan, karena data publik berasal dari ayam petelur, persilangan, dan ayam lokal [9];
- evaluasi otomatis terhadap standar umur dengan verifikasi dokter hewan, tanpa diagnosis.

**Batasan.** SEN0567 kualitatif [21], sehingga amonia ditampilkan sebagai tren. Akurasi model dapat turun pada foto dari sumber berbeda [22], sehingga akurasi dilaporkan terpisah untuk foto rover dan foto HP.

### 2.3. Arsitektur dan Cara Kerja Prototype

![Cara kerja sistem BROVER](../06_Project_Concept_BROVER/assets/03_arsitektur_sistem_brover.png)

*Gambar 1. Arsitektur dan cara kerja BROVER. Sumber: rancangan Tim Asprak.*

**Alur kerja.**
1. **Ambil data:** sensor mencatat udara 24 jam; rover memotret feses di titik zona tiga kali sehari; pada BROVER Saku, peternak memotret feses dengan HP.
2. **Olah:** model CV feses berjalan di Orange Pi 3B untuk BROVER Kandang dan di server untuk BROVER Saku; data udara dibandingkan dengan standar umur.
3. **Tampilkan:** dasbor menyajikan peringatan, tren harian, dan triase tiga tombol.
4. **Tindak lanjut:** ABK memeriksa zona, dan laporan satu klik dikirim ke dokter hewan hanya atas persetujuan peternak.

**Status kesiapan teknis** mengacu pada Permenristekdikti Nomor 42 Tahun 2016 [23].

| Subsistem | TKT Saat Ini | Akhir *Bootcamp* | Akhir Program |
| :--- | :-: | :-: | :-: |
| Gerak, kendali web, rem darurat; rover Tahap 1 sudah lulus uji | 4 | 6 | 7 |
| Dasbor web; versi awal sudah berjalan | 4 | 6 | 7 |
| Sensor udara 24 jam dan dok | 3 | 5 | 7 |
| CV feses; model belum dilatih | 3 | 5 | 6 sampai 7 |
| **Sistem utuh** | **3** | **6** | **7** |

### 2.4. Potensi Pasar, Model Bisnis, dan Rencana Hilirisasi

**Analisis pasar.** Jawa Barat memproduksi 765,74 juta ekor broiler per tahun [1]. Target awal adalah peternak binaan Dinas Pangan dan Pertanian Kota Cimahi, peternakan mitra pilot, dan 6 farm mitra PT Zara di Bogor dengan 85.000 ekor. Tagihan dibayar setelah panen karena RHPP kemitraan terbit 3 sampai 7 hari setelah panen [24].

**Titik impas peternak.** Satu ekor ayam terselamatkan bernilai Rp22.100 sampai Rp36.400, yaitu harga ayam hidup [25, 26] dikurangi sisa pakan pada FCR 1,61 [27] dan harga pakan GPMT [28]. BROVER Kandang impas pada 21 sampai 34 ekor per siklus atau perbaikan FCR sekitar 0,004 pada kandang 10.000 ekor.

**Biaya tim.** Kunjungan dihitung dari UMK Kota Cimahi [29] per jam [30] dan umur alat 4 tahun [31], sehingga modal unit kembali dalam 9,7 sampai 13,5 siklus. Pembelian Unit berada di atas batas bawah biaya Rp8,5 sampai 9,4 juta, dan cicilan KUR [32] per siklusnya lebih rendah daripada langganan.

**Proyeksi.** Tahun 2027 dua unit pilot; 2028 delapan sampai sebelas unit bila LoI PT Zara terwujud; 2029 sepuluh sampai lima belas unit agar tim impas, hanya 0,29 persen produksi Jawa Barat [33].

**Dua paket.** Model dan dasbor yang sama dijual dalam dua versi untuk dua segmen [34]. Survei 100 peternak broiler menunjukkan pengetahuan, bukan biaya, yang paling menentukan kesiapan adopsi IoT [35], sehingga Saku menjadi jalur coba. Kesediaan membayar diuji lewat wawancara sekitar 10 peternak sebelum Demo Day.

**Pilot.** Izin foto Januari 2027, kesepakatan tertulis Februari 2027, dan pilot satu sampai dua siklus Mei sampai Agustus 2027.

---

## 3. Business Model Canvas

![Business Model Canvas BROVER](../06_Project_Concept_BROVER/assets/07_business_model_canvas_brover.png)

*Gambar 2. Business Model Canvas BROVER. Sumber: BPS 2025, paparan PT Zara dan PT Edura, dan riset harga 29 November 2026; olahan Tim Asprak.*

BMC dibaca dari kanan, yaitu untuk siapa dan nilai apa yang diberikan, lalu ke kiri, yaitu cara menghasilkannya, lalu ke bawah, yaitu biaya dan pendapatan [36].

| No | Blok | Pertanyaan Penuntun | Isi |
| :-: | :--- | :--- | :--- |
| 1 | *Customer Segments* | Untuk siapa? | Peternak kecil 3.000 sampai 5.000 ekor memakai BROVER Saku; peternak menengah dan besar mulai 10.000 ekor memakai BROVER Kandang; pembangun kandang seperti PT Zara memakai Pembelian Unit |
| 2 | *Value Propositions* | Mengapa peternak memilih BROVER? | Udara kandang terpantau 24 jam terhadap standar umur; feses dicek tiga kali sehari lewat foto seragam yang ditandai AI; bukti rapi ke dokter hewan dalam satu klik; tetap jalan tanpa internet; dibayar setelah panen |
| 3 | *Channels* | Lewat mana sampai ke peternak? | Uji lapangan bersama Dinas Pangan dan Pertanian Kota Cimahi; *bundling* bersama pembangun kandang; TSO, *poultry shop*, dan koperasi |
| 4 | *Customer Relationships* | Bagaimana pelanggan dijaga? | Pendampingan pasang dok; notifikasi dan grup WhatsApp; kunjungan dan laporan hasil per siklus agar kontrak diperpanjang |
| 5 | *Revenue Streams* | Dari mana pendapatan? | BROVER Saku Rp75.000 per siklus; BROVER Kandang Rp750.000 per siklus, minimal 6 siklus; Pembelian Unit Rp11,5 juta |
| 6 | *Key Resources* | Apa yang dibutuhkan? | Tim TI ITS dan dokter hewan UNJ; model CV feses dan data uji lokal; armada unit rover; HKI berupa hak cipta perangkat lunak dan desain |
| 7 | *Key Activities* | Apa yang dikerjakan tim? | Rakit dan uji unit; latih model; kunjungan perawatan dan sanitasi; pilot bersama dokter hewan |
| 8 | *Key Partners* | Siapa yang membantu? | PT Edura Cipta Gemilang untuk dukungan *in-kind*; PT Zara Propertifarm Indonesia; dokter hewan dan Biologi UNJ; Dinas Pangan dan Pertanian Kota Cimahi; pemasok lokal |
| 9 | *Cost Structure* | Biaya apa saja? | Modal unit, biaya variabel, dan biaya tetap, dijelaskan di bawah |

**Arti biaya:**
- **Modal unit:** HPP Rp8,18 juta eceran atau sekitar Rp6,71 juta grosir, kembali dari langganan dalam 9,7 sampai 13,5 siklus.
- **Biaya variabel:** biaya yang bertambah setiap ada satu unit lagi yang dilayani, yaitu kunjungan teknisi 2 sampai 4 jam sesuai upah UMK per jam, BBM, dan cadangan sensor, sebesar Rp54.600 sampai 120.500 per unit per siklus.
- **Biaya tetap:** biaya yang dibayar berapa pun jumlah unitnya, yaitu server Rp139.000 per bulan. Mulai 10 sampai 15 unit, usaha menggaji satu teknisi tetap.
- **HKI** masuk *Key Resources* sebagai sumber daya intelektual. Biayanya kecil dan sekali, yaitu Rp200.000 per pencatatan ciptaan dan Rp250.000 per desain industri untuk lembaga pendidikan [37].

Unit hanya melayani satu kandang selama kontrak. Bila dipindahkan, unit menjalani protokol pembersihan dan disinfeksi delapan langkah yang mengacu pada WOAH Bab 6.5 [38].

---

## 4. Rencana Kerja

### 4.1. Jadwal Pengembangan Purwarupa

Masa *bootcamp* dan *prototyping* berlangsung Desember 2026 sampai Februari 2027. Kolom Mg1 sampai Mg12 adalah minggu ke-1 sampai ke-12.

| No | Kegiatan | Penanggung Jawab | Mg1 | Mg2 | Mg3 | Mg4 | Mg5 | Mg6 | Mg7 | Mg8 | Mg9 | Mg10 | Mg11 | Mg12 |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | Pendampingan: 4 modul *bootcamp* dan mentoring 3 pilar | Seluruh tim | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| 2 | Rover Tahap 2: Raspberry Pi 4, kamera pada servo, LED, dudukan sensor | Ahmad, Hikari | ■ | ■ | ■ | | | | | | | | | |
| 3 | Firmware: sensor jarak, pencatatan sensor 24 jam, pengingat putaran | Ahmad | | ■ | ■ | ■ | ■ | ■ | | | | | | |
| 4 | CV feses: latih detektor Apache-2.0, ekspor ONNX, uji di Raspberry Pi 4 | Arya | ■ | ■ | ■ | ■ | ■ | ■ | | | | | | |
| 5 | Dasbor: standar umur, catatan ABK, triase, laporan satu klik | Ahmad, Aditya | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | | |
| 6 | Mekanik Tahap 3: motor, driver, baterai, ban, casing, *carrier PCB* | Ahmad, Hikari | | | ■ | ■ | ■ | ■ | ■ | ■ | | | | |
| 7 | Data uji lokal: foto rover dan HP berpasangan, validasi label dokter hewan | Arya, Dr. drh. Atin | | | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | | |
| 8 | Migrasi Orange Pi 3B dan RKNN INT8 | Arya | | | | | | | ■ | ■ | ■ | ■ | | |
| 9 | Uji bak sekam lembap | Ahmad, Hikari | | | | | | | | ■ | ■ | | | |
| 10 | Dok, pencatatan 24 jam, dan uji baterai minimal 3 jam | Ahmad | | | | | | | | | ■ | ■ | | |
| 11 | Kalibrasi SEN0567 terhadap alat acuan | Ahmad, Dr. drh. Atin | | | | | | | | | ■ | ■ | ■ | |
| 12 | Jalur server BROVER Saku | Arya, Ahmad | | | | | | | | | | ■ | ■ | ■ |
| 13 | Integrasi, uji KPI, dan sesi pendek di kandang mitra | Seluruh tim | | | | | | | | | | ■ | ■ | ■ |
| 14 | *Pitch deck*, BMC final, video demo | Hikari, Aditya | | | | | | | | | | | ■ | ■ |
| 15 | Kesepakatan uji coba tertulis dengan Dinas dan peternakan mitra | Hikari, Dr. drh. Atin | | | | | | | | | ■ | ■ | ■ | ■ |
| 16 | Manajemen proyek dan administrasi: rapat mingguan, laporan kemajuan, berkas lomba | Hikari | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ |
| 17 | Wawancara kesediaan membayar sekitar 10 peternak | Hikari, Aditya | | ■ | ■ | ■ | ■ | ■ | ■ | ■ | | | | |

**Target akhir bulan:**
- **Desember 2026:** rover Tahap 2 dan model awal berjalan.
- **Januari 2027:** rover lolos uji bak sekam, model berjalan di Orange Pi 3B, dan wawancara harga peternak selesai.
- **Februari 2027:** purwarupa utuh siap demo dan kesepakatan uji coba tertulis dengan dua mitra.

### 4.2. Peta Jalan dan Target Kesiapterapan Teknologi

**Target TKT.** Sistem utuh saat ini berada pada TKT 3, dengan subsistem gerak dan dasbor pada TKT 4. Targetnya TKT 6 pada akhir *bootcamp* Februari 2027, yaitu demonstrasi purwarupa di lingkungan relevan, dan TKT 7 pada akhir program Agustus 2027, yaitu demonstrasi di kandang mitra. Kenaikan dibuat bertahap karena uji di lingkungan relevan harus mendahului uji di lingkungan sebenarnya [39], dan teknologi peternakan presisi unggas belum banyak menjadi produk komersial [40]. Target F1 0,80 dipilih karena akurasi model feses turun ke 0,69 sampai 0,78 saat diuji pada data dari sumber berbeda [20, 22].

| Milestone | Waktu | Indikator Keberhasilan Teknis |
| :--- | :--- | :--- |
| M1 | Akhir Desember 2026 | Servo kamera dan sensor tampil di dasbor; model *baseline* berjalan di Raspberry Pi 4 |
| M2 | Akhir Januari 2027 | Rover melintasi bak sekam lembap tanpa kandas; model RKNN INT8 berjalan di Orange Pi 3B |
| M3 | Akhir Februari 2027 | Video FPV di bawah 400 ms; rem aktif paling lama 500 ms; *runtime* minimal 3 jam; data sensor 24 jam minimal 95 persen lengkap; F1 per sumber foto dengan target 0,80; kesepakatan uji coba tertulis |
| M4 | Maret sampai April 2027 | Demo Day dan LoI adopsi saat Business Matching |
| M5 | Mei sampai Agustus 2027 | Pilot satu sampai dua siklus, laporan evaluasi efek, draf HKI |

| Risiko Teknis | Mitigasi |
| :--- | :--- |
| Rover kandas di sekam lembap | Ban besar dan motor *metal-gear*; uji bak sekam Januari 2027 |
| Akurasi turun pada foto HP | Data uji berpasangan rover dan HP; Saku dirilis setelah akurasi terukur |
| SEN0567 kualitatif | Ditampilkan sebagai tren; kalibrasi terhadap alat acuan saat pilot |

### 4.3. Target Luaran dan Indikator Keberhasilan

| Jenis Luaran | Luaran | Indikator Keberhasilan | Waktu |
| :--- | :--- | :--- | :--- |
| Produk fisik | Purwarupa BROVER Kandang: rover, sensor udara, dan dok | Lulus KPI keselamatan, *runtime* minimal 3 jam, uji bak sekam, dan sesi pendek di kandang | Februari 2027 |
| Produk digital | Dasbor PWA dan halaman kendali rover | Panel standar umur, tren harian, triase, dan laporan satu klik berjalan | Februari 2027 |
| Model AI | Detektor feses Apache-2.0 dalam format ONNX dan RKNN INT8 | F1 pada data uji lokal dilaporkan per sumber foto | Februari 2027 |
| Data | Data uji lokal feses broiler di atas sekam dengan label yang divalidasi dokter hewan | Jumlah sampel dan sebaran kelas dilaporkan | Februari 2027 |
| Dokumentasi | Laporan uji fungsi, spesifikasi teknis, SOP sanitasi, protokol pemindahan unit | Dokumen lengkap dan dipakai saat pilot | Februari sampai Maret 2027 |
| HKI | Draf hak cipta perangkat lunak dan desain *carrier PCB*, kajian paten sederhana | Draf diajukan | Mei sampai Agustus 2027 |
| Kesiapan adopsi | *Pitch deck*, BMC, kesepakatan uji coba tertulis, LoI adopsi | Dokumen bertanda tangan | Kesepakatan Februari 2027; LoI April 2027 |
| Pilot | Data satu sampai dua siklus penuh | Deplesi dan FCR dibandingkan dengan pembanding dan titik impas | Agustus 2027 |

---

## 4. Profil Tim

| No | Nama Anggota | Program Studi atau Keahlian | Peran dalam Tim |
| :-: | :--- | :--- | :--- |
| 1 | M. Hikari Reiziq Rakhmadinta, Ketua | Teknologi Informasi ITS; perancangan produk, konsep produk IoT, manajemen proyek; sedang menyusun Tugas Akhir tentang deteksi objek feses ayam di perangkat *edge* | *Hustler*: perancangan produk dan konsep produk IoT, kemitraan, *pitching*, manajemen tim, administrasi |
| 2 | Ahmad Syauqi Reza, Anggota 1 | Teknologi Informasi ITS; arsitektur sistem, IoT, website, *backend* | *Hacker*: arsitektur sistem, IoT dan firmware ESP32, website, *backend* Golang |
| 3 | Arya Bisma Putra Refman, Anggota 2 | Teknologi Informasi ITS; *deep learning*, *computer vision* | *Hacker*: CV feses: data, pelatihan, kuantisasi INT8, evaluasi, inferensi |
| 4 | Aditya Reza Daffansyah, Anggota 3 | Teknologi Informasi ITS; desain produk, UI/UX | *Hipster*: desain UI/UX dasbor dan casing, BMC, proposal |
| 5 | Dr. drh. Atin Supiyani, M.Si., Anggota 4 | Biologi UNJ; fisiologi dan kesehatan hewan | Pakar domain veteriner: validasi biologi, yaitu validasi label data uji lokal, kamus gejala, ambang THI dan amonia, validasi klinis, dan etika uji lapangan |

**Rekam jejak, diisi tim:** prestasi, publikasi, dan proyek setiap anggota.

**Manajemen proyek:** Ketua bertindak sebagai manajer proyek. Tim rapat sinkronisasi ITS dan UNJ setiap minggu, menggelar demo internal setiap akhir bulan, mencatat tugas di GitHub, dan meninjau daftar risiko setiap minggu. Kehadiran *bootcamp* dan mentoring dijaga minimal 80 persen.

| Alur Kerja | Penanggung Jawab Utama | Pendukung |
| :--- | :--- | :--- |
| Produk dan konsep produk IoT | Hikari | Ahmad |
| Arsitektur sistem, IoT, dan firmware | Ahmad | Hikari |
| Website dan *backend* | Ahmad | Aditya untuk desain UI |
| *Computer vision* feses | Arya | Dr. drh. Atin untuk validasi label |
| Validasi biologi dan etika uji lapangan | Dr. drh. Atin | Hikari |
| Kemitraan, *pitching*, dan administrasi | Hikari | Aditya |
| Desain, BMC, dan proposal | Aditya | Hikari |

---

## 5. Lampiran

Portofolio ketua dan anggota tim dilampirkan pada salinan docx di luar repositori. Berkas wajib lain yang disiapkan terpisah:
- formulir pendaftaran;
- kartu identitas atau KTM;
- pakta integritas;
- tautan foto atau video purwarupa, **diisi tim**, yaitu rover Tahap 1 berjalan lewat web, uji rem darurat 500 ms, dan dasbor awal;
- hasil pengisian Katsinov.

---

## 6. Daftar Pustaka

1. Badan Pusat Statistik. Produksi daging ayam ras pedaging menurut provinsi [Internet]. Jakarta: BPS; 2025 [dikutip 28 Nov 2026]. Tersedia dari: https://www.bps.go.id/id/statistics-table/2/NDg4IzI=/produksi-daging-ayam-ras-pedaging-menurut-provinsi.html
2. Sumiati, Fadilah R, Darmawan A, Nadia R. Invited review: challenges and constraints to the sustainability of poultry farming in Indonesia. Anim Biosci. 2025;38(4):802-817. doi:10.5713/ab.24.0678
3. PT Medion Technical Education & Consultation. Overview of poultry disease analysis 2025 & disease projection 2026 [Internet]. Bandung: PT Medion; 2026 [dikutip 28 Nov 2026]. Tersedia dari: https://www.medion.co.id/en/info-medion/overview-of-poultry-disease-analysis-2025-disease-projection-2026/
4. Hartady T, Sugandi SD, Viqih M. A Case of Avian Influenza Co-Infection and Multifactorial Diseases in a Broiler Chicken Farm in Majalengka, West Java, Indonesia. Vet Sci. 2026;13(4):364. doi:10.3390/vetsci13040364
5. Sunandar, Suandy I, Nurbiyanti N, Arief RA, Rachmawati AD, Pertela G, et al. Pola penggunaan anti mikrob pada peternakan mandiri ayam broiler di Kabupaten Bogor. Acta Vet Indones. 2024;12(1):83-90.
6. Wilcox CH, Anang A, Asmara IY, Mayasari N, Siahaan MN, Sandilands V. Factors affecting animal welfare on commercial broiler chicken farms in West Java, Indonesia. Anim Welf. 2025;34:e78. doi:10.1017/awf.2025.10052
7. Miles DM, Branton SL, Lott BD. Atmospheric Ammonia is Detrimental to the Performance of Modern Commercial Broilers. Poult Sci. 2004;83(10):1650-1654. doi:10.1093/ps/83.10.1650
8. detikFinance. Harga ayam di kandang anjlok lagi [Internet]. Jakarta: detikcom; 4 Okt 2026 [dikutip 28 Nov 2026]. Tersedia dari: https://finance.detik.com/berita-ekonomi-bisnis/d-8691259/harga-ayam-di-kandang-anjlok-lagi
9. Machuve D, Nwankwo E, Mduma N, Mbelwa J. Poultry diseases diagnostics models using deep learning. Front Artif Intell. 2022;5:733345. doi:10.3389/frai.2022.733345
10. Octopus Biosafety. FAQ: XO broiler robot [Internet] [dikutip 28 Nov 2026]. Tersedia dari: https://www.octopusbiosafety.com/en/faq/xo-en/
11. Pramuwidyatama MG, Indrawan D, Boeters M, Poetri ON, Saatkamp HW, Hogeveen H. Economic impact of highly pathogenic avian influenza outbreaks in Western Java smallholder broiler farms. Prev Vet Med. 2023;212:105833. doi:10.1016/j.prevetmed.2022.105833
12. PT Zara Propertifarm Indonesia. Bedah syarat dan tuntas proposal Hackathon 2026: case study in poultry business industry [materi sosialisasi]. Jakarta: Hackathon Deep Tech UNJ 2026; 2026. hal. 11.
13. Dinas Pangan dan Pertanian Kota Cimahi. Rencana strategis Dinas Pangan dan Pertanian tahun 2025-2029 [Internet]. Cimahi: Pemerintah Kota Cimahi; 2025 [dikutip 28 Nov 2026]. Tersedia dari: https://ppid.cimahikota.go.id/image/document/dinas-pangan-dan-pertanian-rencana-strategis-dinas-pangan-dan-pertanian-tahun-2025-2029.pdf
14. Dennis IC, Abeyesinghe SM, Demmers TGM. The behaviour of commercial broilers in response to a mobile robot. Br Poult Sci. 2020;61(5):483-492. doi:10.1080/00071668.2020.1759785
15. Orange Pi. Orange Pi 3B [Internet] [dikutip 28 Nov 2026]. Tersedia dari: http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-3B.html
16. Cobb-Vantress. Cobb broiler management guide [Internet]. Siloam Springs: Cobb; 2021 [dikutip 28 Nov 2026]. Tersedia dari: https://www.cobbgenetics.com/assets/Cobb-Files/Broiler-Guide_English-2021-min.pdf
17. Aviagen. Ross broiler management handbook [Internet]. Huntsville: Aviagen; 2025 [dikutip 28 Nov 2026]. Tersedia dari: https://aviagen.com/assets/Tech_Center/Ross_Broiler/Aviagen-ROSS-Broiler-Handbook-EN.pdf
18. Big Dutchman. ChickenBoy [brosur] [dikutip 28 Nov 2026]. Tersedia dari: https://cdn.bigdutchman.com/fileadmin/content/poultry/products/en/Poultry-growing-ChickenBoy-Big-Dutchman-en.pdf
19. BroilerX. Smartfarm IoT [Internet]. Yogyakarta: BroilerX [dikutip 28 Nov 2026]. Tersedia dari: https://www.broilerx.com/teknologi/iot
20. Rai R. Henomaly dan dasbor aremyhens.fit [perangkat lunak]. GitHub; 2026 [dikutip 28 Nov 2026]. Tersedia dari: https://github.com/RishitRai/Henomaly
21. DFRobot. SEN0567 NH3 sensor wiki [Internet] [dikutip 28 Nov 2026]. Tersedia dari: https://wiki.dfrobot.com/sen0567/
22. Chidziwisano G, Samikwa E, Daka C. Deep learning methods for poultry disease prediction using images. Comput Electron Agric. 2025;230:109765. doi:10.1016/j.compag.2024.109765
23. Kementerian Riset, Teknologi, dan Pendidikan Tinggi RI. Peraturan Menteri Riset, Teknologi, dan Pendidikan Tinggi Nomor 42 Tahun 2016 tentang Pengukuran dan Penetapan Tingkat Kesiapterapan Teknologi. Berita Negara RI Tahun 2016 Nomor 1010.
24. Amam, Harsita PA. Evaluasi usaha ternak ayam broiler sistem kemitraan inti plasma berbasis index performance (IP). Jurnal Peternakan. 2024;21(1):48-57.
25. detikFinance. Alasan harga ayam di peternak dipatok paling murah Rp 19.500/kg [Internet]. Jakarta: detikcom; 7 Jul 2026 [dikutip 28 Nov 2026]. Tersedia dari: https://finance.detik.com/berita-ekonomi-bisnis/d-8562724/alasan-harga-ayam-di-peternak-dipatok-paling-murah-rp-19-500-kg
26. Badan Pangan Nasional. Peraturan Badan Pangan Nasional Nomor 6 Tahun 2024 tentang Harga Acuan Pembelian di Tingkat Produsen dan Harga Acuan Penjualan di Tingkat Konsumen Komoditas Jagung, Telur Ayam Ras, dan Daging Ayam Ras. Jakarta: Bapanas; 2024.
27. Zulfan, Daud M, Ikram F. Performance comparison of broiler chickens reared in closed versus stage slatted-floor open-sided houses: a case study of broiler farmers under an inti-plasma partnership model in Indonesia. Acta Sci Anim Sci. 2025;48:e74435. doi:10.4025/actascianimsci.v48i1.74435
28. Kontan. Harga pakan naik, peternak ayam hadapi tekanan margin [Internet]. 2026 Sep 19 [dikutip 29 Nov 2026]. Tersedia dari: https://industri.kontan.co.id/news/harga-pakan-naik-peternak-ayam-hadapi-tekanan-margin
29. Hukumonline. Besaran UMP dan UMK Jawa Barat 2026 [Internet]. 2026 Jan 2 [dikutip 29 Nov 2026]. Tersedia dari: https://www.hukumonline.com/berita/a/ump-dan-umk-jabar-2026-lt695805af72d43
30. Pemerintah Republik Indonesia. Peraturan Pemerintah Nomor 35 Tahun 2021 tentang Perjanjian Kerja Waktu Tertentu, Alih Daya, Waktu Kerja dan Waktu Istirahat, dan Pemutusan Hubungan Kerja. Jakarta; 2021.
31. Kementerian Keuangan RI. Peraturan Menteri Keuangan Nomor 72 Tahun 2023 tentang Penyusutan Harta Berwujud dan/atau Amortisasi Harta Tak Berwujud untuk Keperluan Perpajakan. Jakarta: Kementerian Keuangan; 2023.
32. Kontan. Pemerintah gelontorkan penyaluran kredit program Rp 332 triliun pada 2026 [Internet]. 2026 Jan 27 [dikutip 29 Nov 2026]. Tersedia dari: https://nasional.kontan.co.id/news/pemerintah-gelontorkan-penyaluran-kredit-program-rp-332-triliun-pada-2026
33. Rogers EM. Diffusion of innovations. 5th ed. New York: Free Press; 2003.
34. Shapiro C, Varian HR. Versioning: the smart way to sell information. Harv Bus Rev. 1998;76(6):106-114.
35. Sutanto A, Tonda R, Rahayu ID, Widodo W, Saadu M, Rahmawati A, et al. Analysis of Readiness Factors Influencing IoT Adoption in the Broiler Industry: Economic Implications in Malang Raya. BIO Web Conf. 2025;201:04001. doi:10.1051/bioconf/202520104001
36. Osterwalder A, Pigneur Y. Business Model Generation: A Handbook for Visionaries, Game Changers, and Challengers. Hoboken: John Wiley & Sons; 2010.
37. Pemerintah Republik Indonesia. Peraturan Pemerintah Nomor 45 Tahun 2024 tentang Jenis dan Tarif atas Jenis Penerimaan Negara Bukan Pajak yang Berlaku pada Kementerian Hukum dan Hak Asasi Manusia. Jakarta; 2024. Tersedia dari: https://peraturan.go.id/files/pp-no-45-tahun-2024.pdf
38. World Organisation for Animal Health. Terrestrial Animal Health Code: Chapter 6.5 Biosecurity procedures in poultry production [Internet]. Paris: WOAH [dikutip 28 Nov 2026]. Tersedia dari: https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/current/chapitre_biosecu_poul_production.pdf
39. Mankins JC. Technology readiness assessments: A retrospective. Acta Astronaut. 2009;65(9-10):1216-1223. doi:10.1016/j.actaastro.2009.03.058
40. Rowe E, Dawkins MS, Gebhardt-Henrich SG. A Systematic Review of Precision Livestock Farming in the Poultry Sector: Is Technology Focussed on Improving Bird Welfare? Animals. 2019;9(9):614. doi:10.3390/ani9090614

---

## Hitungan Kata

Dihitung otomatis tanpa nomor sitasi dan sintaks gambar; isi tabel ikut dihitung.

| Bagian | Batas Template | Jumlah Kata |
| :--- | :-: | :-: |
| 1. Executive Summary | 500 | 480 |
| 2.1 Deskripsi permasalahan dan target pengguna | bagian dari 1.000 | 186 |
| 2.2 Solusi dan teknologi | 500 | 386 |
| 2.3 Arsitektur dan cara kerja | 250 | 146 |
| 2.4 Pasar, model bisnis, dan hilirisasi | 250 | 233 |
| **Total Bab 2** | **1.000** | **951** |
| 4.2 Peta jalan dan target TKT | 250 | 243 |

