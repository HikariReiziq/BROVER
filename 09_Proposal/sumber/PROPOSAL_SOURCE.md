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
BROVER adalah sistem inspeksi multisensor untuk kandang ayam broiler. Sistem ini memantau suhu, kelembapan, dan tren amonia kandang selama 24 jam, menskrining tanda penyakit pencernaan pada feses dengan *computer vision*, lalu meneruskan bukti yang rapi ke dokter hewan. BROVER tidak mendiagnosis penyakit.

Populasi broiler Indonesia mencapai 3,32 miliar ekor per tahun [@bps], dan sekitar 40 persen pasokannya berasal dari peternak kecil dan menengah yang sebagian besar masih memakai kandang terbuka dengan pengawasan manual [@sumiati]. Penyakit klinis broiler didominasi CRD, colibacillosis, dan koksidiosis [@medion], sering muncul sebagai koinfeksi [@hartady], sementara keputusan antibiotik di peternakan mandiri hampir selalu diambil tanpa dokter hewan [@sunandar]. Di Jawa Barat, 62 persen titik ukur di 14 farm berada pada zona THI *severe discomfort* dengan RH rerata 81,9 persen [@wilcox], dan amonia 50 sampai 75 ppm menurunkan bobot akhir broiler 6 sampai 9 persen [@miles]. Per Oktober 2026 harga ayam hidup di kandang berada di bawah biaya produksi peternak [@detik_okt], sehingga solusi harus murah dan dibayar per siklus.

Karena itu, BROVER bertujuan membantu anak kandang atau ABK dan peternak memeriksa feses dan kondisi udara setiap hari secara tercatat, menemukan yang menyimpang dari standar umur, lalu meneruskan bukti ke dokter hewan.

Solusi *deeptech* BROVER terdiri atas empat bagian. Pertama, `Rover Inspeksi` dikendalikan lewat web di Wi-Fi lokal, berkeliling sesuai jadwal yang diatur peternak, lalu memotret feses di titik zona tetap dengan kamera pada servo dua posisi dan lampu LED yang seragam. Jadwal bawaan dari tim adalah pagi, siang, dan sore. Kedua, sensor suhu, kelembapan, dan sensor amonia di rover mencatat udara setiap menit selama 24 jam, baik saat rover parkir di dok maupun saat berkeliling. Ketiga, model CV feses berlisensi Apache-2.0 dikuantisasi INT8 dan berjalan di komputer *edge* ber-NPU, sehingga inti sistem tetap berjalan tanpa internet. Keempat, dasbor web menampilkan standar umur Cobb 500 dan Ross 308, tren deplesi, pakan, dan air, triase tiga tombol, serta laporan satu klik ke dokter hewan.

Kebaruan BROVER ada pada integrasi untuk kandang Indonesia: foto feses seragam di titik zona yang sama setiap hari, udara yang tercatat 24 jam, data uji lokal feses broiler di atas sekam yang belum tersedia di data publik [@machuve], dan alur verifikasi dokter hewan. Biayanya jauh di bawah robot impor seperti Octopus XO yang dijual 20 sampai 34 ribu euro [@octopus]. BROVER Saku berbasis foto HP seharga Rp75 ribu per siklus melayani peternak kecil, sedangkan BROVER Kandang dengan rover per kandang seharga Rp750 ribu per siklus atau Pembelian Unit Rp11,5 juta melayani peternak menengah dan besar. Biaya paket tertutup bila 21 sampai 34 ekor ayam terselamatkan per siklus untuk BROVER Kandang, atau 2,1 sampai 3,4 ekor untuk BROVER Saku.

Pada akhir *bootcamp* Bulan 3, tim menargetkan purwarupa terintegrasi yang didemonstrasikan di lingkungan relevan dengan target TKT 6, data uji lokal feses broiler berlabel dokter hewan, dan KPI terukur. Kesepakatan uji coba tertulis dengan Dinas Pangan dan Pertanian Kota Cimahi dan peternakan mitra ditargetkan Bulan 2, sebelum sesi di kandang mitra. Pada akhir tahap hilirisasi, targetnya uji lapangan satu sampai dua siklus dengan target TKT 7, evaluasi efek terhadap deplesi dan FCR, dan draf HKI.
<!-- /WORDS -->

---

## 2. Substansi Inovasi

### 2.1. Deskripsi Permasalahan dan Target Pengguna

<!-- WORDS:s21 -->
Margin kotor normal peternakan broiler kecil di Jawa Barat hanya sekitar Rp5,28 juta per siklus [@pramu], sehingga kematian tambahan 150 sampai 240 ekor sudah menghapus margin satu siklus. Empat masalah berikut mendasari inovasi ini.

1. Keputusan antibiotik di peternakan mandiri hampir selalu diambil tanpa dokter hewan [@sunandar], padahal penyakit broiler sering muncul sebagai koinfeksi [@hartady]. Bagaimana peternak dan ABK memiliki catatan harian feses dan udara yang langsung dipakai dokter hewan?
2. Sebagian besar titik ukur di kandang Jawa Barat berada pada zona THI *severe discomfort* [@wilcox], dan amonia 50 sampai 75 ppm menurunkan bobot akhir 6 sampai 9 persen [@miles]. Bagaimana udara kandang dapat dipantau 24 jam tanpa bergantung pada internet?
3. Peternak kecil dan menengah menopang sekitar 40 persen pasokan broiler [@sumiati], tetapi umumnya tidak punya modal untuk alat. Seberapa andal skrining feses dari foto HP dibanding foto rover?
4. Harga ayam hidup sedang berada di bawah biaya produksi peternak [@detik_okt]. Apakah biaya pemantauan BROVER tertutup oleh ayam yang terselamatkan atau perbaikan FCR?

*Tabel 1. Calon pengguna dan kebutuhannya.*

| Pengguna | Kebutuhan | Paket |
| :--- | :--- | :--- |
| Peternak kecil 3.000 sampai 5.000 ekor, umumnya kandang terbuka | Murah dan tanpa perangkat | BROVER Saku |
| Peternak menengah dan besar mulai 10.000 ekor | Data per zona yang tetap tercatat tanpa internet | BROVER Kandang |
| Mitra pembangun kandang seperti PT Zara Propertifarm Indonesia | Peta jalannya menyebut AI dan IoT untuk pemantauan kesehatan ayam dan FCR [@zara] | Pembelian Unit |
| Dokter hewan, TSO, dan Dinas Pangan dan Pertanian Kota Cimahi lewat UPTD Puskeswan [@renstra] | Laporan dengan bukti yang rapi | Penerima laporan |
<!-- /WORDS -->

### 2.2. Solusi dan Teknologi

<!-- WORDS:s22 -->
BROVER terdiri atas `Rover Inspeksi`, sensor udara 24 jam di rover, dok di dalam kandang, model CV feses, dan dasbor web. Rover berkeliling sesuai jadwal yang diatur peternak, dengan notifikasi ke HP ABK. Jadwal bawaan dari tim adalah pagi, siang, dan sore setelah masa *brooding* [@cobb]; robot bergerak serupa sudah diuji tiga kali sehari sepanjang siklus broiler komersial [@dennis].

*Tabel 2. Komponen deeptech.*

| Komponen | Isi | Alasan |
| :--- | :--- | :--- |
| *Computer vision* di *edge* | Detektor feses Apache-2.0, INT8 di NPU komputer *edge* | Tetap berjalan saat internet mati; lisensi memungkinkan produk dijual |
| IoT dan *embedded system* | ESP32 untuk gerak dan rem darurat otomatis 500 ms; sensor suhu, kelembapan, dan sensor amonia | Kendali *real-time* terpisah dari komputer AI |
| Robotika lapangan | Rover 4WD, servo kamera dua posisi, dok pengisian | Foto feses seragam dan udara di banyak zona dengan satu set sensor |
| *Edge-cloud* | SQLite di rover, sinkronisasi ke server, PWA Next.js | Data tetap tersimpan saat sinyal putus |

*Tabel 3. BROVER dibanding cara konvensional.*

| Aspek | Cara Konvensional | BROVER |
| :--- | :--- | :--- |
| Pengamatan feses | Dilihat sekilas saat berkeliling, tidak tercatat | Foto berstandar per zona sesuai jadwal, ditandai CV, dan diarsipkan |
| Udara | Termometer di satu titik dinding, dibaca sesekali | Suhu, RH, dan tren amonia dicatat 24 jam |
| Standar umur | Tabel kertas | Evaluasi otomatis terhadap Cobb 500 dan Ross 308 [@cobb] [@ross] |
| Laporan | Foto lewat pesan singkat | Paket bukti satu klik |

*Tabel 4. Posisi terhadap solusi yang ada.*

| Solusi | Fungsi Menurut Sumber Resmi | Perbedaan BROVER |
| :--- | :--- | :--- |
| ChickenBoy [@chickenboy] | Robot di rel atas ayam dengan kamera dan sensor iklim; harga tidak dicantumkan | Tanpa rel, dibayar per siklus |
| Octopus XO [@octopus] | Robot penggaru sekam yang mencatat iklim; 20 sampai 34 ribu euro | Fokus skrining feses; Rp750 ribu per siklus |
| BroilerX dan Chickin [@broilerx] | Kontrol iklim IoT dan pencatatan harian | Skrining feses per zona tidak ditemukan di laman resminya |
| Henomaly [@henomaly] | Kamera tetap untuk CV feses | Akurasinya turun ke 74,6 sampai 78,2 persen pada data PCR |

Kebaruan BROVER ada pada integrasi untuk kandang Indonesia:
- foto feses seragam per zona dan udara 24 jam dalam satu alat;
- data uji lokal feses broiler di atas sekam berlabel dokter hewan, yang belum ada di data publik [@machuve];
- evaluasi otomatis terhadap standar umur dengan verifikasi dokter hewan, tanpa diagnosis.

Batasannya, sensor amonia bersifat kualitatif [@dfrobot], sehingga amonia ditampilkan sebagai tren. Akurasi model dapat turun pada foto dari sumber berbeda [@chidzi], sehingga akurasi dilaporkan terpisah untuk foto rover dan foto HP.
<!-- /WORDS -->

### 2.3. Arsitektur dan Cara Kerja Prototype

![Cara kerja sistem BROVER](../06_Project_Concept_BROVER/assets/03_arsitektur_sistem_brover.png)

*Gambar 1. Arsitektur dan cara kerja BROVER. Sumber: rancangan Tim Asprak.*

<!-- WORDS:s23 -->
BROVER bekerja dalam empat langkah.

1. **Ambil data:** sensor mencatat udara 24 jam; rover memotret feses di titik zona sesuai jadwal; pada BROVER Saku, peternak memotret feses dengan HP.
2. **Olah:** model CV feses berjalan di komputer *edge* ber-NPU untuk BROVER Kandang dan di server untuk BROVER Saku; data udara dibandingkan dengan standar umur.
3. **Tampilkan:** dasbor menyajikan peringatan, tren harian, dan triase tiga tombol.
4. **Tindak lanjut:** ABK memeriksa zona, dan laporan satu klik dikirim ke dokter hewan hanya atas persetujuan peternak.

Tabel 5 mengacu pada Permenristekdikti Nomor 42 Tahun 2016 [@permen].

*Tabel 5. TKT per subsistem.*

| Subsistem | TKT Saat Ini | Akhir *Bootcamp* | Akhir Program |
| :--- | :-: | :-: | :-: |
| Gerak, kendali web, rem darurat; rover Tahap 1 sudah lulus uji | 4 | 6 | 7 |
| Dasbor web; versi awal sudah berjalan | 4 | 6 | 7 |
| Sensor udara 24 jam dan dok | 3 | 5 | 7 |
| CV feses; model belum dilatih | 3 | 5 | 6 sampai 7 |
| **Sistem utuh** | **3** | **6** | **7** |
<!-- /WORDS -->

### 2.4. Potensi Pasar, Model Bisnis, dan Rencana Hilirisasi

<!-- WORDS:s24 -->
Jawa Barat memproduksi 765,74 juta ekor broiler per tahun [@bps]. Target awal adalah peternak binaan Dinas Pangan dan Pertanian Kota Cimahi, peternakan mitra pilot, dan 6 farm mitra PT Zara di Bogor dengan 85.000 ekor. Model dan dasbor yang sama dijual dalam dua paket untuk dua segmen [@shapiro]. Survei 100 peternak broiler menunjukkan pengetahuan, bukan biaya, yang paling menentukan kesiapan adopsi IoT [@sutanto], sehingga BROVER Saku menjadi jalur coba sebelum BROVER Kandang.

Satu ekor ayam terselamatkan bernilai Rp22.100 sampai Rp36.400, yaitu harga ayam hidup [@detik_jul] [@perbadan] dikurangi sisa pakan pada FCR 1,61 [@zulfan] dan harga pakan GPMT [@gpmt]. BROVER Kandang impas bagi peternak pada 21 sampai 34 ekor per siklus atau perbaikan FCR sekitar 0,004 pada kandang 10.000 ekor. Tagihan dibayar setelah panen karena RHPP kemitraan terbit 3 sampai 7 hari setelah panen [@amam].

Biaya kunjungan tim dihitung dari UMK Kota Cimahi [@umk] per jam [@pp35] dan umur alat 4 tahun [@pmk], sehingga modal unit kembali dalam 9,7 sampai 13,5 siklus. Pembelian Unit berada di atas batas bawah biaya Rp8,5 sampai 9,4 juta, dan cicilan KUR [@kur] per siklusnya lebih rendah daripada langganan.

Hilirisasi dimulai dengan izin foto Bulan 1, wawancara harga sekitar 10 peternak dan kesepakatan uji coba tertulis Bulan 2, lalu pilot satu sampai dua siklus pada tahap hilirisasi. Tahun 2027 ditargetkan dua unit pilot; 2028 delapan sampai sebelas unit bila LoI PT Zara terwujud; 2029 sepuluh sampai lima belas unit agar tim impas, hanya 0,29 persen produksi Jawa Barat [@rogers].
<!-- /WORDS -->

---

## 3. Business Model Canvas

![Business Model Canvas BROVER](../06_Project_Concept_BROVER/assets/07_business_model_canvas_brover.png)

*Gambar 2. Business Model Canvas BROVER. Sumber: BPS 2025, paparan PT Zara dan PT Edura, dan riset harga 29 November 2026; olahan Tim Asprak.*

BMC dibaca dari kanan, yaitu untuk siapa dan nilai apa yang diberikan, lalu ke kiri, yaitu cara menghasilkannya, lalu ke bawah, yaitu biaya dan pendapatan [@osterwalder]. Isi setiap blok dirangkum pada Tabel 6.

*Tabel 6. Isi Business Model Canvas BROVER.*

| No | Blok | Pertanyaan Penuntun | Isi |
| :-: | :--- | :--- | :--- |
| 1 | *Customer Segments* | Untuk siapa? | Peternak kecil 3.000 sampai 5.000 ekor memakai BROVER Saku; peternak menengah dan besar mulai 10.000 ekor memakai BROVER Kandang; pembangun kandang seperti PT Zara memakai Pembelian Unit |
| 2 | *Value Propositions* | Mengapa peternak memilih BROVER? | Udara kandang terpantau 24 jam terhadap standar umur; feses dicek sesuai jadwal lewat foto seragam yang ditandai AI; bukti rapi ke dokter hewan dalam satu klik; tetap jalan tanpa internet; dibayar setelah panen |
| 3 | *Channels* | Lewat mana sampai ke peternak? | Uji lapangan bersama Dinas Pangan dan Pertanian Kota Cimahi; *bundling* bersama pembangun kandang; TSO, *poultry shop*, dan koperasi |
| 4 | *Customer Relationships* | Bagaimana pelanggan dijaga? | Pendampingan pasang dok; notifikasi dan grup WhatsApp; kunjungan dan laporan hasil per siklus agar kontrak diperpanjang |
| 5 | *Revenue Streams* | Dari mana pendapatan? | BROVER Saku Rp75.000 per siklus; BROVER Kandang Rp750.000 per siklus, minimal 6 siklus; Pembelian Unit Rp11,5 juta |
| 6 | *Key Resources* | Apa yang dibutuhkan? | Tim TI ITS dan dokter hewan UNJ; model CV feses dan data uji lokal; armada unit rover; HKI berupa hak cipta perangkat lunak dan desain |
| 7 | *Key Activities* | Apa yang dikerjakan tim? | Rakit dan uji unit; latih model; kunjungan perawatan dan sanitasi; pilot bersama dokter hewan |
| 8 | *Key Partners* | Siapa yang membantu? | PT Edura Cipta Gemilang untuk dukungan *in-kind*; PT Zara Propertifarm Indonesia; dokter hewan dan Biologi UNJ; Dinas Pangan dan Pertanian Kota Cimahi; pemasok lokal |
| 9 | *Cost Structure* | Biaya apa saja? | Modal unit, biaya variabel, dan biaya tetap, dijelaskan di bawah |

Arti setiap biaya pada blok *Cost Structure* dan posisi HKI dijelaskan berikut ini.
- **Modal unit:** HPP Rp8,18 juta eceran atau sekitar Rp6,71 juta grosir, kembali dari langganan dalam 9,7 sampai 13,5 siklus.
- **Biaya variabel:** biaya yang bertambah setiap ada satu unit lagi yang dilayani, yaitu kunjungan teknisi 2 sampai 4 jam sesuai upah UMK per jam, BBM, dan cadangan sensor, sebesar Rp54.600 sampai 120.500 per unit per siklus.
- **Biaya tetap:** biaya yang dibayar berapa pun jumlah unitnya, yaitu server Rp139.000 per bulan. Mulai 10 sampai 15 unit, usaha menggaji satu teknisi tetap.
- **HKI** masuk *Key Resources* sebagai sumber daya intelektual. Biayanya kecil dan sekali, yaitu Rp200.000 per pencatatan ciptaan dan Rp250.000 per desain industri untuk lembaga pendidikan [@pp45].

Unit hanya melayani satu kandang selama kontrak. Bila dipindahkan, unit menjalani protokol pembersihan dan disinfeksi delapan langkah yang mengacu pada WOAH Bab 6.5 [@woah].

---

## 4. Rencana Kerja

### 4.1. Jadwal Pengembangan Purwarupa

Masa *bootcamp* dan *prototyping* berlangsung tiga bulan, yaitu Bulan 1 sampai Bulan 3. Kolom Mg1 sampai Mg12 adalah minggu ke-1 sampai ke-12, yaitu Mg1 sampai Mg4 untuk Bulan 1, Mg5 sampai Mg8 untuk Bulan 2, dan Mg9 sampai Mg12 untuk Bulan 3. Kegiatan diurutkan menurut minggu mulai, dan setiap anggota memegang paling banyak dua kegiatan pada minggu yang sama. Pendampingan *bootcamp* dan manajemen proyek berjalan sepanjang masa ini sehingga tidak ditulis sebagai baris. Penanggung jawab ditulis dengan nama panggilan, yaitu Reza untuk Ahmad Syauqi Reza, Daffan untuk Aditya Reza Daffansyah, dan Bu Atin untuk Dr. drh. Atin Supiyani, M.Si.

*Tabel 7. Jadwal pengembangan purwarupa 3 bulan, Bulan 1 sampai Bulan 3.*

| No | Kegiatan | Penanggung Jawab | Mg1 | Mg2 | Mg3 | Mg4 | Mg5 | Mg6 | Mg7 | Mg8 | Mg9 | Mg10 | Mg11 | Mg12 |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | Rover Tahap 2: Raspberry Pi 4, servo kamera, LED, dudukan sensor | Reza | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| 2 | Pengadaan komponen Tahap 3 dan desain casing | Hikari, Daffan | ■ | ■ | ■ |  |  |  |  |  |  |  |  |  |
| 3 | Model *baseline* CV feses dari data publik, uji di Raspberry Pi 4 | Arya | ■ | ■ | ■ | ■ |  |  |  |  |  |  |  |  |
| 4 | Izin foto dari peternakan mitra | Hikari |  | ■ | ■ |  |  |  |  |  |  |  |  |  |
| 5 | Firmware: sensor jarak, pencatatan 24 jam, pengingat putaran | Reza |  | ■ | ■ | ■ | ■ |  |  |  |  |  |  |  |
| 6 | Dasbor tahap 1: standar umur, catatan ABK, notifikasi | Reza, Daffan |  |  | ■ | ■ | ■ | ■ |  |  |  |  |  |  |
| 7 | Rakit Tahap 3: motor, driver, baterai, ban, casing, *carrier PCB* | Hikari |  |  |  | ■ | ■ | ■ |  |  |  |  |  |  |
| 8 | Data uji lokal: foto rover dan HP berpasangan, validasi label | Arya, Bu Atin |  |  |  | ■ | ■ | ■ | ■ |  |  |  |  |  |
| 9 | Wawancara kesediaan membayar sekitar 10 peternak | Daffan |  |  |  |  | ■ | ■ | ■ |  |  |  |  |  |
| 10 | Kesepakatan uji coba tertulis dengan Dinas dan peternakan mitra | Hikari, Bu Atin |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| 11 | Migrasi model INT8 ke komputer *edge* ber-NPU | Arya |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| 12 | Uji bak sekam lembap | Hikari, Reza |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| 13 | Dasbor tahap 2: triase 3 tombol dan laporan 1-klik | Reza, Daffan |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |
| 14 | Dok, uji baterai minimal 3 jam, dan kalibrasi sensor amonia | Hikari, Bu Atin |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| 15 | Jalur server BROVER Saku | Arya |  |  |  |  |  |  |  |  | ■ | ■ | ■ |  |
| 16 | Integrasi, uji KPI, dan sesi pendek di kandang mitra | Seluruh tim |  |  |  |  |  |  |  |  |  | ■ | ■ | ■ |
| 17 | *Pitch deck*, BMC final, video demo | Daffan, Hikari |  |  |  |  |  |  |  |  |  |  | ■ | ■ |

Target akhir setiap bulan mengikuti batang pada Tabel 7.
- **Bulan 1:** rover Tahap 2 dan model *baseline* berjalan, komponen Tahap 3 tiba, dan izin foto dari peternakan mitra ditandatangani.
- **Bulan 2:** rover lolos uji bak sekam, model berjalan di komputer *edge* ber-NPU, data uji lokal terkumpul, wawancara harga selesai, dan kesepakatan uji coba tertulis ditandatangani.
- **Bulan 3:** purwarupa utuh siap demo, KPI terukur, dan video demo selesai.

### 4.2. Peta Jalan dan Target Kesiapterapan Teknologi

<!-- WORDS:s42 -->
Sistem utuh saat ini berada pada TKT 3, dengan subsistem gerak dan dasbor pada TKT 4. Targetnya TKT 6 pada akhir *bootcamp* Bulan 3, yaitu demonstrasi purwarupa di lingkungan relevan, dan TKT 7 pada akhir tahap hilirisasi, yaitu demonstrasi di kandang mitra. Kenaikan dibuat bertahap karena uji di lingkungan relevan harus mendahului uji di lingkungan sebenarnya [@mankins], dan teknologi peternakan presisi unggas belum banyak menjadi produk komersial [@rowe]. Target F1 0,80 dipilih karena akurasi model feses turun ke 0,69 sampai 0,78 saat diuji pada data dari sumber berbeda [@chidzi] [@henomaly].

*Tabel 8. Milestone teknis.*

| Milestone | Waktu | Indikator Keberhasilan Teknis |
| :--- | :--- | :--- |
| M1 | Akhir Bulan 1 | Servo kamera dan sensor tampil di dasbor; model *baseline* berjalan di Raspberry Pi 4 |
| M2 | Akhir Bulan 2 | Rover melintasi bak sekam lembap tanpa kandas; model INT8 berjalan di komputer *edge* ber-NPU; kesepakatan uji coba tertulis |
| M3 | Akhir Bulan 3 | Video FPV di bawah 400 ms; rem aktif paling lama 500 ms; *runtime* minimal 3 jam; data sensor 24 jam minimal 95 persen lengkap; F1 per sumber foto dengan target 0,80 |
| M4 | Demo Day dan Business Matching | Demo alat dan LoI adopsi |
| M5 | Tahap hilirisasi, 4 bulan | Pilot satu sampai dua siklus, laporan evaluasi efek, draf HKI |

*Tabel 9. Risiko dan mitigasi.*

| Risiko Teknis | Mitigasi |
| :--- | :--- |
| Rover kandas di sekam lembap | Ban besar dan motor *metal-gear*; uji bak sekam Bulan 2 |
| Akurasi turun pada foto HP | Data uji berpasangan rover dan HP; Saku dirilis setelah akurasi terukur |
| Sensor amonia kualitatif | Ditampilkan sebagai tren; kalibrasi terhadap alat acuan saat pilot |
<!-- /WORDS -->

### 4.3. Target Luaran dan Indikator Keberhasilan

*Tabel 10. Target luaran dan indikator keberhasilan.*

| Jenis Luaran | Luaran | Indikator Keberhasilan | Waktu |
| :--- | :--- | :--- | :--- |
| Produk fisik | Purwarupa BROVER Kandang: rover, sensor udara, dan dok | Lulus KPI keselamatan, *runtime* minimal 3 jam, uji bak sekam, dan sesi pendek di kandang | Akhir Bulan 3 |
| Produk digital | Dasbor PWA dan halaman kendali rover | Panel standar umur, tren harian, triase, dan laporan satu klik berjalan | Akhir Bulan 3 |
| Model AI | Detektor feses Apache-2.0 dalam format ONNX dan INT8 untuk NPU | F1 pada data uji lokal dilaporkan per sumber foto | Akhir Bulan 3 |
| Data | Data uji lokal feses broiler di atas sekam dengan label yang divalidasi dokter hewan | Jumlah sampel dan sebaran kelas dilaporkan | Bulan 2 |
| Dokumentasi | Laporan uji fungsi, spesifikasi teknis, SOP sanitasi, protokol pemindahan unit | Dokumen lengkap dan dipakai saat pilot | Bulan 3 sampai Demo Day |
| HKI | Draf hak cipta perangkat lunak dan desain *carrier PCB*, kajian paten sederhana | Draf diajukan | Tahap hilirisasi |
| Kesiapan adopsi | *Pitch deck*, BMC, kesepakatan uji coba tertulis, LoI adopsi | Dokumen bertanda tangan | Kesepakatan Bulan 2; LoI saat Business Matching |
| Pilot | Data satu sampai dua siklus penuh | Deplesi dan FCR dibandingkan dengan pembanding dan titik impas | Akhir tahap hilirisasi |

---

## 4. Profil Tim

| No | Nama Anggota | Program Studi atau Keahlian | Peran dalam Tim |
| :-: | :--- | :--- | :--- |
| 1 | M. Hikari Reiziq Rakhmadinta, Ketua | Teknologi Informasi ITS; perancangan produk, konsep produk IoT, manajemen proyek; sedang menyusun Tugas Akhir tentang deteksi objek feses ayam di perangkat *edge* | *Hustler*: perancangan produk dan konsep produk IoT, pengadaan dan perakitan perangkat keras, kemitraan, *pitching*, manajemen tim, administrasi |
| 2 | Ahmad Syauqi Reza, Anggota 1 | Teknologi Informasi ITS; arsitektur sistem, IoT, website, *backend* | *Hacker*: arsitektur sistem, IoT dan firmware ESP32, website, *backend* Golang |
| 3 | Arya Bisma Putra Refman, Anggota 2 | Teknologi Informasi ITS; *deep learning*, *computer vision* | *Hacker*: CV feses, yaitu data, pelatihan, kuantisasi INT8, evaluasi, inferensi, dan server BROVER Saku |
| 4 | Aditya Reza Daffansyah, Anggota 3 | Teknologi Informasi ITS; desain produk, UI/UX | *Hipster*: desain UI/UX dasbor dan casing, BMC, proposal, wawancara harga |
| 5 | Dr. drh. Atin Supiyani, M.Si., Anggota 4 | Biologi UNJ; fisiologi dan kesehatan hewan | Pakar domain veteriner: validasi biologi, yaitu validasi label data uji lokal, kamus gejala, ambang THI dan amonia, validasi klinis, dan etika uji lapangan |

Rekam jejak setiap anggota, yaitu prestasi, publikasi, dan proyek, **diisi tim**.

Hikari sebagai ketua bertindak sebagai manajer proyek. Tim rapat sinkronisasi ITS dan UNJ setiap minggu, menggelar demo internal setiap akhir bulan, mencatat tugas di GitHub, dan meninjau daftar risiko setiap minggu. Kehadiran *bootcamp* dan mentoring dijaga minimal 80 persen. Pembagian alur kerja dirangkum pada Tabel 11 dengan nama panggilan yang sama seperti Tabel 7.

*Tabel 11. Matriks tanggung jawab tim.*

| Alur Kerja | Penanggung Jawab Utama | Pendukung |
| :--- | :--- | :--- |
| Produk dan konsep produk IoT; pengadaan dan rakit perangkat keras | Hikari | Reza |
| Arsitektur sistem, firmware, website, dan *backend* | Reza | Daffan untuk desain UI |
| *Computer vision* feses dan server BROVER Saku | Arya | Bu Atin untuk validasi label |
| Validasi biologi dan etika uji lapangan | Bu Atin | Hikari |
| Kemitraan, *pitching*, dan administrasi | Hikari | Daffan |
| Desain, BMC, proposal, dan wawancara harga | Daffan | Hikari |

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

<!-- REFS -->
