# Draf Proposal BROVER untuk Hackathon Deep Tech UNJ 2026

> **Status draf:** berkas ini dibangun dari `sumber/PROPOSAL_SOURCE.md` dengan `python3 09_Proposal/sumber/build_proposal.py`. Ubah sumbernya lalu bangun ulang agar nomor sitasi tetap urut. Isi proposal mengikuti urutan template resmi panitia. Data pribadi seperti NIM, NIP, NIK, nomor HP, email, dan tanda tangan tidak ditulis di repositori publik, melainkan diisi pada salinan docx di luar repositori. Hitungan kata per bagian ada di akhir dokumen.

---

## Sampul

**Judul Inovasi:** BROVER: Sistem Inspeksi Multisensor Berbasis AI dan *Edge-Cloud* untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler

**Bidang Challenge:** D-FARM UNJ, *Focus Challenge* Smart Poultry Production

**Nama Tim Inovator:** Asprak

- **Ketua Tim:** M. Hikari Reiziq Rakhmadinta
- **Anggota Tim 1:** Dr. drh. Atin Supiyani, M.Si.
- **Anggota Tim 2:** Ahmad Syauqi Reza
- **Anggota Tim 3:** Arya Bisma Putra Refman
- **Anggota Tim 4:** Aditya Reza Daffansyah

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
| Anggota Tim 1 | Dr. drh. Atin Supiyani, M.Si., Dosen UNJ |
| Anggota Tim 2 | Ahmad Syauqi Reza, Mahasiswa ITS |
| Anggota Tim 3 | Arya Bisma Putra Refman, Mahasiswa ITS |
| Anggota Tim 4 | Aditya Reza Daffansyah, Mahasiswa ITS |

Tempat, tanggal, nama pihak yang mengetahui, dan tanda tangan diisi pada salinan docx.

---

## 1. Executive Summary

Populasi ayam broiler Indonesia mencapai 3,32 miliar ekor per tahun [1], namun sebagian besar kandang rakyat masih dipantau secara manual. Di lapangan, penyakit klinis broiler didominasi CRD, colibacillosis, dan koksidiosis [2], sementara keputusan pemberian antibiotik di peternakan mandiri hampir selalu diambil tanpa dokter hewan [3]. Tekanan iklim tropis memperberat risiko ini karena survei pada 14 peternakan di Jawa Barat menemukan 62 persen titik ukur berada pada zona panas tidak nyaman dengan kelembapan rerata 81,9 persen [4]. Tekanan penyakit, panas lembap, amonia, dan tipisnya margin peternak menuntut alat pemantauan yang terjangkau, bekerja tanpa internet, serta dibayar mengikuti siklus panen.

Menjawab hal tersebut, BROVER hadir sebagai sistem inspeksi multisensor untuk memeriksa feses dan kondisi kandang harian, membandingkannya dengan standar umur, lalu meneruskan laporan ke dokter hewan tanpa mengklaim diagnosis. Solusi ini memadukan empat komponen *deeptech*. Pertama, Rover Inspeksi berkeliling lorong kandang sesuai jadwal peternak lewat Wi-Fi lokal untuk memotret kotoran memakai kamera dan lampu LED. Kedua, sensor suhu, kelembapan, dan amonia di rover memantau kondisi kandang selama 24 jam, baik saat berkeliling maupun saat parkir di dok. Ketiga, model *computer vision* feses berlisensi Apache-2.0 dikuantisasi INT8 agar berjalan *offline* di *edge computer*. Keempat, dasbor web menampilkan standar umur seperti Cobb 500 dan Ross 308, tren deplesi, pakan, dan air, triase tiga tombol, serta lapor ke dokter hewan.

Kebaruan BROVER terletak pada penyatuan foto feses per zona di kandang, pemantauan kondisi kandang 24 jam, penyusunan data uji lokal feses broiler di atas sekam berlabel dokter hewan, serta verifikasi dokter hewan. Biayanya jauh di bawah robot kandang impor Octopus XO seharga 20 sampai 34 ribu euro [5]. BROVER ditawarkan lewat Sewa per Siklus Rp750 ribu per kandang dengan perawatan ditanggung tim, atau Pembelian Unit Rp11,5 juta bagi peternak menengah ke atas dan pembangun kandang. Di kandang 10.000 ekor, biaya sewa impas bila 21 sampai 34 ekor ayam terselamatkan per siklus, kurang dari 0,4 persen populasi, atau perbaikan efisiensi pakan 0,004, dengan umur pakai perangkat 4 tahun.

Pada akhir *bootcamp* Bulan 3, tim kami menargetkan purwarupa terintegrasi di lingkungan relevan pada TKT 6, data uji lokal berlabel dokter hewan, dan KPI terukur, didahului kesepakatan uji coba secara lisan bersama Dinas Perikanan dan Peternakan Kabupaten Bandung Barat serta peternakan mitra pada Bulan 2. Pada akhir tahap hilirisasi, tim menargetkan uji lapangan satu sampai dua siklus pada TKT 7, evaluasi efek terhadap deplesi dan FCR, serta draf HKI.

---

## 2. Substansi Inovasi

### 2.1. Deskripsi Permasalahan dan Target Pengguna

Rumusan masalah yang dijawab BROVER:

1. Bagaimana menyatukan rover, *computer vision* feses, dan monitoring kondisi kandang 24 jam menjadi laporan terstandar bagi dokter hewan?
2. Bagaimana menjaga pemantauan suhu, kelembapan, amonia 24 jam, dan skrining feses tetap berjalan tanpa internet?
3. Seberapa andal skrining feses dari kamera rover berlampukan LED seragam dibanding foto ponsel cadangan?
4. Apakah biaya sewa BROVER per siklus tertutup oleh ayam terselamatkan atau perbaikan FCR dibanding siklus sebelumnya?

*Tabel 1. Calon pengguna dan kebutuhannya.*

| Pengguna | Kebutuhan | Skema |
| :--- | :--- | :--- |
| Peternak broiler menengah dan besar mulai 10.000 ekor | Monitoring kondisi kandang 24 jam dan skrining feses *offline* | Sewa per Siklus atau Pembelian Unit |
| Pembangun kandang seperti PT Zara Propertifarm Indonesia | Paket AI dan IoT untuk kesehatan ayam dan FCR | Pembelian Unit |
| Dokter hewan, TSO, dan Dispernakan Kabupaten Bandung Barat | Laporan kondisi kandang berisi foto dan grafik terstruktur | Penerima laporan |

### 2.2. Solusi dan Teknologi

BROVER adalah kendaraan inspeksi beroda pembawa kamera dan seperangkat sensor yang berkeliling lorong kandang sesuai jadwal peternak. Saat berkeliling, BROVER memotret kotoran ayam dengan cahaya seragam untuk diskrining AI sambil memantau suhu, kelembapan, dan tren amonia per zona, lalu tetap memantau kondisi kandang 24 jam saat parkir di dok. Bila lorong terhalang, pekerja dapat mengunggah foto ponsel sebagai cadangan lewat Wi-Fi lokal rover. Tahap awal memakai kendali web nirkabel menuju gerak otomatis.

Dengan arsitektur *edge-cloud*, komputer mini Raspberry Pi atau Orange Pi di rover mengolah foto dan menyimpan data lokal tanpa internet, lalu menyinkronkannya ke *cloud* dan website saat koneksi pulih.

*Tabel 2. Komponen deeptech.*

| Komponen | Peran di BROVER | Manfaat |
| :--- | :--- | :--- |
| *Computer vision* di *edge* | Model AI Apache-2.0 penanda kotoran abnormal di komputer mini | Jalan *offline* dan legal dijual |
| IoT dan sistem tertanam | Rem otomatis setengah detik, sensor suhu, kelembapan, amonia | Aman dekat ayam, pantau 24 jam |
| Robotika lapangan | Rover empat roda, kamera dua posisi, dok pengisian | Foto seragam dan banyak zona |
| Arsitektur *edge-cloud* | Raspberry Pi atau Orange Pi tersinkron ke *cloud* dan web | Data aman *offline*, akses mudah |

*Tabel 3. BROVER dibanding cara konvensional.*

| Aspek | Cara Konvensional | BROVER |
| :--- | :--- | :--- |
| Pengamatan feses | Dilihat sekilas, tidak tercatat | Foto seragam per zona, ditandai AI |
| Kondisi kandang | Termometer dinding sesekali | Suhu, kelembapan, tren amonia 24 jam |
| Standar umur | Tabel kertas | Evaluasi otomatis Cobb 500 dan Ross 308 |
| Laporan | Foto tercecer lewat pesan singkat | Lapor ke dokter hewan satu klik |

*Tabel 4. Posisi terhadap solusi yang ada.*

| Solusi | Fungsi Sumber Resmi | Perbedaan BROVER |
| :--- | :--- | :--- |
| ChickenBoy | Robot rel atas ayam dengan kamera dan sensor | Tanpa rel, sewa per siklus |
| Octopus XO | Robot penggaru sekam 20 sampai 34 ribu euro | Fokus feses, Rp750 ribu per siklus |
| BroilerX dan Chickin | Kontrol iklim IoT dan pencatatan harian | Skrining feses per zona belum ada |
| Henomaly | Kamera tetap skrining feses | Akurasi turun ke 74,6 sampai 78,2 persen di PCR |

Batasannya, sensor amonia bersifat kualitatif sehingga tampil sebagai tren, dan akurasi dilaporkan terpisah untuk foto rover dan ponsel cadangan.

### 2.3. Arsitektur dan Cara Kerja Prototype

![Cara kerja sistem BROVER](../06_Project_Concept_BROVER/assets/03_arsitektur_sistem_brover.png)

*Gambar 1. Arsitektur dan cara kerja BROVER. Sumber: rancangan Tim Asprak.*

BROVER bekerja dalam empat tahap:

1. **Ambil data:** sensor memantau kondisi kandang 24 jam dan rover memotret feses terjadwal, dengan ponsel via Wi-Fi lokal sebagai cadangan.
2. **Olah:** model CV feses berjalan *offline* di *edge* rover, sedangkan data kondisi kandang dibandingkan otomatis dengan standar Cobb 500 dan Ross 308.
3. **Tampilkan:** dasbor web menyajikan peringatan, tren deplesi, pakan, air, dan triase tiga tombol.
4. **Tindak lanjut:** ABK memeriksa zona, dan laporan dikirim ke dokter hewan hanya atas izin peternak.

*Tabel 5. TKT per subsistem mengacu Permenristekdikti Nomor 42 Tahun 2016.*

| Subsistem | Saat Ini | Akhir *Bootcamp* | Akhir Program |
| :--- | :-: | :-: | :-: |
| Gerak, kendali web, rem darurat, purwarupa awal teruji | 4 | 6 | 7 |
| Dasbor web awal sudah berjalan | 4 | 6 | 7 |
| Sensor kondisi kandang, suhu dan kelembapan dirakit, amonia dan dok menyusul | 4 | 5 | 7 |
| CV feses, model belum dilatih | 3 | 5 | 6 sampai 7 |
| **Sistem utuh** | **3** | **6** | **7** |

### 2.4. Potensi Pasar, Model Bisnis, dan Rencana Hilirisasi

Produksi broiler Jawa Barat mencapai 765,74 juta ekor per tahun [1], termasuk 11,04 juta ekor di Kabupaten Bandung Barat [6]. Pasar awal mencakup peternak binaan Dispernakan Kabupaten Bandung Barat, peternakan mitra uji coba, serta 6 farm mitra PT Zara di Bogor berkapasitas 85.000 ekor. Wawancara awal dengan Ibu Nirowati, Medik Veteriner Ahli Muda Dispernakan Kabupaten Bandung Barat, mengarahkan BROVER ke peternakan menengah ke atas dengan penekanan pada kejelasan titik impas dan daya tahan alat.

Berdasarkan harga ayam, pakan, dan FCR 1,61 [7], satu ekor ayam terselamatkan bernilai Rp22.100 sampai Rp36.400. Di kandang 10.000 ekor, sewa Rp750 ribu per siklus impas pada 21 sampai 34 ekor terselamatkan, kurang dari 0,4 persen populasi, atau perbaikan FCR 0,004. Tagihan dibayar setelah panen mengikuti RHPP 3 sampai 7 hari [8].

Biaya perawatan mengacu UMK Kabupaten Bandung Barat 2026 [9] dan umur alat 4 tahun [10], memberi margin kontribusi sewa 81 sampai 92 persen dengan balik modal unit 9,7 sampai 13,4 siklus. Pembelian Unit Rp11,5 juta memberi margin kotor 19 sampai 39 persen dengan cicilan KUR lebih ringan daripada sewa.

Hilirisasi dimulai izin foto Bulan 1, wawancara harga dan kesepakatan uji coba Bulan 2, lalu uji lapangan 1 sampai 2 siklus. Target adopsi: 2 unit uji lapangan 2027, 8 sampai 11 unit 2028 bila LoI PT Zara terwujud, dan 10 sampai 15 unit 2029 agar usaha impas.

---

## 3. Business Model Canvas

![Business Model Canvas BROVER](../06_Project_Concept_BROVER/assets/07_business_model_canvas_brover.png)

*Gambar 2. Business Model Canvas BROVER. Sumber: BPS 2025, BPS Jawa Barat 2024, paparan PT Zara dan PT Edura, riset harga 30 November 2026, dan olahan Tim Asprak.*

BMC dibaca dari kanan, yaitu untuk siapa dan nilai apa yang diberikan, lalu ke kiri, yaitu cara menghasilkannya, lalu ke bawah, yaitu biaya dan pendapatan. Isi sembilan blok dirangkum pada Tabel 6.

*Tabel 6. Isi Business Model Canvas BROVER.*

| No | Blok | Pertanyaan Penuntun | Isi |
| :-: | :--- | :--- | :--- |
| 1 | *Customer Segments* | Untuk siapa? | Peternak broiler menengah dan besar mulai 10.000 ekor memakai skema Sewa per Siklus atau Pembelian Unit, serta pembangun kandang seperti PT Zara memakai Pembelian Unit. |
| 2 | *Value Propositions* | Mengapa peternak memilih BROVER? | Monitoring kondisi kandang 24 jam untuk suhu, kelembapan, dan amonia dibanding standar umur Cobb dan Ross, jalan tanpa internet karena data tersimpan dan diproses di rover, feses dicek terjadwal dengan foto seragam yang ditandai AI, bayar setelah panen mengikuti RHPP dengan perawatan ditanggung pada skema sewa, serta lapor ke dokter hewan lewat bukti foto dan grafik dalam satu klik. |
| 3 | *Channels* | Lewat mana sampai ke peternak? | Demo dan uji lapangan bersama Dispernakan Kabupaten Bandung Barat lewat UPT Puskeswan, paket bersama pembangun kandang baru, serta kanal TSO dan *poultry shop*. |
| 4 | *Customer Relationships* | Bagaimana pelanggan dijaga? | Pendampingan pasang dok dan pelatihan ABK di lokasi, notifikasi WhatsApp untuk pengingat putaran dan peringatan, serta kunjungan perawatan dan laporan hasil per siklus agar kontrak berlanjut. |
| 5 | *Revenue Streams* | Dari mana pendapatan? | Sewa per Siklus Rp750.000 per kandang minimal 6 siklus dengan bayar setelah panen, perawatan ditanggung tim, dan margin kontribusi 81 sampai 92 persen. Pembelian Unit Rp11,5 juta per unit dengan garansi satu tahun, opsi KUR, dan margin kotor 19 sampai 39 persen. |
| 6 | *Key Resources* | Apa yang dibutuhkan? | Tim multidisiplin TI, teknisi IoT, dan dokter hewan, armada unit rover untuk skema sewa, model CV feses terbuka Apache-2.0 dan data uji lokal feses broiler berlabel dokter hewan, serta HKI berupa hak cipta perangkat lunak dan desain industri. |
| 7 | *Key Activities* | Apa yang dikerjakan tim? | Rakit dan uji unit rover, sensor, dan dok, latih model AI CV feses dari data uji lokal, kunjungan perawatan dan sanitasi unit, serta uji lapangan di kandang mitra bersama dokter hewan. |
| 8 | *Key Partners* | Siapa yang membantu? | PT Zara Propertifarm Indonesia untuk paket kandang baru, PT Edura Cipta Gemilang untuk dukungan *in-kind*, Dispernakan Kabupaten Bandung Barat, peternakan broiler mitra uji coba, serta pemasok komponen dan jasa manufaktur lokal. |
| 9 | *Cost Structure* | Biaya apa saja? | Modal unit, biaya variabel per siklus, dan biaya tetap, dijelaskan di bawah. |

Arti setiap biaya pada blok *Cost Structure* dan posisi HKI dijelaskan berikut ini.
- **Modal unit:** HPP Rp8,18 juta eceran atau sekitar Rp6,71 juta grosir, kembali dari skema sewa dalam 9,7 sampai 13,4 siklus sebelum umur ekonomis 4 tahun berakhir.
- **Biaya variabel:** biaya yang bertambah setiap ada satu unit sewa yang dilayani, yaitu kunjungan teknisi 2 sampai 4 jam berbasis UMK Kabupaten Bandung Barat per jam, BBM, dan cadangan penggantian sensor, sebesar Rp53.400 sampai Rp118.000 per unit per siklus.
- **Biaya tetap:** biaya yang dibayar berapa pun jumlah unitnya, yaitu server Rp139.000 per bulan. Mulai 10 sampai 15 unit aktif, usaha menggaji satu teknisi penuh waktu dengan total biaya tetap Rp49,48 juta per tahun.
- **HKI** masuk *Key Resources* sebagai sumber daya intelektual. Tarif pendaftaran untuk lembaga pendidikan kecil dan sekali bayar, yaitu Rp200.000 per pencatatan ciptaan dan Rp250.000 per desain industri sesuai PP Nomor 45 Tahun 2024.

Satu unit sewa hanya melayani satu kandang selama masa kontrak minimal enam siklus. Sewa antarpeternakan jangka pendek dilarang. Apabila unit dipindahkan ke peternakan lain setelah kontrak selesai, unit wajib menjalani protokol delapan langkah pembersihan dan disinfeksi peralatan sesuai pedoman biosekuriti unggas Organisasi Kesehatan Hewan Dunia.

---

## 4. Rencana Kerja

### 4.1. Jadwal Pengembangan Purwarupa

Masa *bootcamp* dan *prototyping* berlangsung tiga bulan, yaitu Bulan 1 sampai Bulan 3. Kolom Mg1 sampai Mg12 adalah minggu ke-1 sampai ke-12, yaitu Mg1 sampai Mg4 untuk Bulan 1, Mg5 sampai Mg8 untuk Bulan 2, dan Mg9 sampai Mg12 untuk Bulan 3. Kegiatan diurutkan menurut minggu mulai, dan setiap anggota memegang paling banyak dua kegiatan pada minggu yang sama. Pendampingan *bootcamp* dan manajemen proyek berjalan sepanjang masa ini sehingga tidak ditulis sebagai baris. Penanggung jawab ditulis dengan nama panggilan, yaitu Reza untuk Ahmad Syauqi Reza, Daffan untuk Aditya Reza Daffansyah, dan Bu Atin untuk Dr. drh. Atin Supiyani, M.Si.

*Tabel 7. Jadwal pengembangan purwarupa 3 bulan, Bulan 1 sampai Bulan 3.*

| No | Kegiatan | Penanggung Jawab | Mg1 | Mg2 | Mg3 | Mg4 | Mg5 | Mg6 | Mg7 | Mg8 | Mg9 | Mg10 | Mg11 | Mg12 |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | Rover Tahap 2: Raspberry Pi, servo kamera, LED, dudukan sensor | Reza | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| 2 | Pengadaan komponen Tahap 3 dan desain casing | Hikari, Daffan | ■ | ■ | ■ |  |  |  |  |  |  |  |  |  |
| 3 | Model *baseline* CV feses dari data publik, uji di Raspberry Pi | Arya | ■ | ■ | ■ | ■ |  |  |  |  |  |  |  |  |
| 4 | Izin foto dari peternakan mitra | Hikari |  | ■ | ■ |  |  |  |  |  |  |  |  |  |
| 5 | Firmware: sensor jarak, pencatatan 24 jam, pengingat putaran | Reza |  | ■ | ■ | ■ | ■ |  |  |  |  |  |  |  |
| 6 | Dasbor tahap 1: standar umur, catatan ABK, notifikasi | Reza, Daffan |  |  | ■ | ■ | ■ | ■ |  |  |  |  |  |  |
| 7 | Rakit Tahap 3: motor, driver, baterai, ban, casing, *carrier PCB* | Hikari |  |  |  | ■ | ■ | ■ |  |  |  |  |  |  |
| 8 | Data uji lokal: foto kamera rover dan ponsel cadangan, validasi label | Arya, Bu Atin |  |  |  | ■ | ■ | ■ | ■ |  |  |  |  |  |
| 9 | Wawancara kesediaan membayar sekitar 10 peternak | Daffan |  |  |  |  | ■ | ■ | ■ |  |  |  |  |  |
| 10 | Kesepakatan uji coba tertulis dengan Dinas dan peternakan mitra | Hikari, Bu Atin |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| 11 | Migrasi model INT8 ke komputer *edge* ber-NPU | Arya |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| 12 | Uji bak sekam lembap | Hikari, Reza |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| 13 | Dasbor tahap 2: triase 3 tombol dan laporan 1-klik | Reza, Daffan |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |
| 14 | Dok, uji baterai minimal 3 jam, dan kalibrasi sensor amonia | Hikari, Bu Atin |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| 15 | Evaluasi ulang, optimasi akurasi, dan uji ketahanan model INT8 di komputer *edge* | Arya |  |  |  |  |  |  |  |  | ■ | ■ | ■ |  |
| 16 | Integrasi, uji KPI, dan sesi pendek di kandang mitra | Seluruh tim |  |  |  |  |  |  |  |  |  | ■ | ■ | ■ |
| 17 | *Pitch deck*, BMC final, video demo | Daffan, Hikari |  |  |  |  |  |  |  |  |  |  | ■ | ■ |

Target akhir setiap bulan mengikuti batang pada Tabel 7.
- **Bulan 1:** rover Tahap 2 dan model *baseline* berjalan, komponen Tahap 3 tiba, dan izin foto dari peternakan mitra ditandatangani.
- **Bulan 2:** rover lolos uji bak sekam, model berjalan di komputer *edge* ber-NPU, data uji lokal terkumpul, wawancara harga selesai, dan kesepakatan uji coba tertulis ditandatangani.
- **Bulan 3:** purwarupa utuh siap demo, model INT8 teroptimasi dan teruji ketahanannya, KPI terukur, serta video demo selesai.

### 4.2. Peta Jalan dan Target Kesiapterapan Teknologi

Sistem utuh saat ini berada pada TKT 3, dengan subsistem gerak, dasbor awal, dan rakitan sensor suhu serta kelembapan di TKT 4. Targetnya TKT 6 pada akhir *bootcamp* Bulan 3, yaitu demonstrasi di lingkungan relevan, dan TKT 7 pada akhir tahap hilirisasi di kandang mitra. Kenaikan bertahap memastikan uji lingkungan relevan mendahului uji sebenarnya. Target F1 0,80 dipilih karena akurasi model feses sering turun ke 0,69 sampai 0,78 pada sumber foto kandang berbeda.

*Tabel 8. Milestone teknis.*

| Milestone | Waktu | Indikator Keberhasilan Teknis |
| :--- | :--- | :--- |
| M1 | Akhir Bulan 1 | Servo kamera dan sensor tampil di dasbor, model *baseline* berjalan di Raspberry Pi |
| M2 | Akhir Bulan 2 | Rover lolos bak sekam lembap, model INT8 berjalan di komputer *edge*, kesepakatan uji coba tertulis |
| M3 | Akhir Bulan 3 | Video FPV di bawah 400 ms, rem aktif paling lama 500 ms, *runtime* minimal 3 jam, data sensor 24 jam minimal 95 persen lengkap, dan F1 dengan target 0,80 |
| M4 | Demo Day dan Business Matching | Demo alat dan LoI adopsi |
| M5 | Tahap hilirisasi, 4 bulan | Uji lapangan satu sampai dua siklus, laporan evaluasi efek, draf HKI |

*Tabel 9. Risiko dan mitigasi.*

| Risiko Teknis | Mitigasi |
| :--- | :--- |
| Rover kandas di sekam lembap | Ban besar dan motor *metal-gear*, diuji di bak sekam Bulan 2 |
| Akurasi turun di kandang baru | Lampu LED seragam, data uji lokal berlabel dokter hewan, tombol Terlihat Normal |
| Sensor amonia kualitatif | Ditampilkan sebagai tren dan dikalibrasi terhadap alat acuan saat uji lapangan |

### 4.3. Target Luaran dan Indikator Keberhasilan

*Tabel 10. Target luaran dan indikator keberhasilan.*

| Jenis Luaran | Luaran | Indikator Keberhasilan | Waktu |
| :--- | :--- | :--- | :--- |
| Produk fisik | Purwarupa BROVER: rover, seperangkat sensor, dan dok | Lulus KPI keselamatan, *runtime* minimal 3 jam, uji bak sekam, dan sesi pendek di kandang | Akhir Bulan 3 |
| Produk digital | Dasbor PWA dan halaman kendali rover | Panel standar umur, tren harian, triase, dan laporan satu klik berjalan | Akhir Bulan 3 |
| Model AI | Detektor feses Apache-2.0 dalam format ONNX dan INT8 untuk NPU | F1 pada data uji lokal dilaporkan terpisah untuk foto rover dan ponsel cadangan | Akhir Bulan 3 |
| Data | Data uji lokal feses broiler di atas sekam dengan label yang divalidasi dokter hewan | Jumlah sampel dan sebaran kelas dilaporkan | Bulan 2 |
| Dokumentasi | Laporan uji fungsi, spesifikasi teknis, SOP sanitasi, protokol pemindahan unit | Dokumen lengkap dan dipakai saat uji lapangan | Bulan 3 sampai Demo Day |
| HKI | Draf hak cipta perangkat lunak dan desain *carrier PCB*, kajian paten sederhana | Draf diajukan | Tahap hilirisasi |
| Kesiapan adopsi | *Pitch deck*, BMC, kesepakatan uji coba tertulis, LoI adopsi | Dokumen bertanda tangan | Kesepakatan Bulan 2 dan LoI saat Business Matching |
| Uji lapangan | Data satu sampai dua siklus penuh | Deplesi dan FCR dibandingkan dengan pembanding dan titik impas | Akhir tahap hilirisasi |

---

## 4. Profil Tim

| No | Nama Anggota | Program Studi atau Keahlian | Peran dalam Tim |
| :-: | :--- | :--- | :--- |
| 1 | M. Hikari Reiziq Rakhmadinta, Ketua | Teknologi Informasi ITS, bidang perancangan produk, konsep produk IoT, dan manajemen proyek. Sedang menyusun Tugas Akhir tentang deteksi objek feses ayam di perangkat *edge* | *Hustler*: perancangan produk dan konsep produk IoT, pengadaan dan perakitan perangkat keras, kemitraan, *pitching*, manajemen tim, administrasi |
| 2 | Dr. drh. Atin Supiyani, M.Si., Anggota 1 | Biologi UNJ, bidang fisiologi dan kesehatan hewan | Pakar domain veteriner: validasi biologi dan klinis produk, validasi data feses serta standar lingkungan kandang, dan pendampingan etika uji lapangan |
| 3 | Ahmad Syauqi Reza, Anggota 2 | Teknologi Informasi ITS, bidang arsitektur sistem, IoT, website, dan *backend* | *Hacker*: arsitektur sistem, IoT dan firmware ESP32, website, *backend* Golang |
| 4 | Arya Bisma Putra Refman, Anggota 3 | Teknologi Informasi ITS, bidang *deep learning* dan *computer vision* | *Hacker*: CV feses, yaitu data, pelatihan, kuantisasi INT8, evaluasi, dan optimasi inferensi di perangkat *edge* |
| 5 | Aditya Reza Daffansyah, Anggota 4 | Teknologi Informasi ITS, bidang desain produk dan UI/UX | *Hipster*: desain UI/UX dasbor dan casing, BMC, proposal, wawancara harga |

Rekam jejak setiap anggota, yaitu prestasi, publikasi, dan proyek, **diisi tim**.

Hikari sebagai ketua bertindak sebagai manajer proyek. Tim rapat sinkronisasi ITS dan UNJ setiap minggu, menggelar demo internal setiap akhir bulan, mencatat tugas di GitHub, dan meninjau daftar risiko setiap minggu. Kehadiran *bootcamp* dan mentoring dijaga minimal 80 persen. Pembagian alur kerja dirangkum pada Tabel 11 dengan nama panggilan yang sama seperti Tabel 7.

*Tabel 11. Matriks tanggung jawab tim.*

| Alur Kerja | Penanggung Jawab Utama | Pendukung |
| :--- | :--- | :--- |
| Produk dan konsep produk IoT, pengadaan, serta rakit perangkat keras | Hikari | Reza |
| Arsitektur sistem, firmware, website, dan *backend* | Reza | Daffan untuk desain UI |
| *Computer vision* feses dan inferensi *edge* | Arya | Bu Atin untuk validasi label |
| Validasi biologi dan etika uji lapangan | Bu Atin | Hikari |
| Kemitraan, *pitching*, dan administrasi | Hikari | Daffan |
| Desain, BMC, proposal, dan wawancara harga | Daffan | Hikari |

---

## 5. Lampiran

Portofolio ketua dan anggota tim dilampirkan pada salinan docx di luar repositori. Berkas wajib lain yang disiapkan terpisah:
- formulir pendaftaran
- kartu identitas atau KTM
- pakta integritas
- dokumentasi wawancara lapangan dan tautan foto atau video purwarupa awal, yaitu rover berjalan lewat web, uji rem darurat 500 ms, dan dasbor awal
- hasil pengisian Katsinov.

---

## 6. Daftar Pustaka

1. Badan Pusat Statistik. Produksi daging ayam ras pedaging menurut provinsi [Internet]. Jakarta: BPS; 2025 [dikutip 28 Nov 2026]. Tersedia dari: https://www.bps.go.id/id/statistics-table/2/NDg4IzI=/produksi-daging-ayam-ras-pedaging-menurut-provinsi.html
2. PT Medion Technical Education & Consultation. Overview of poultry disease analysis 2025 & disease projection 2026 [Internet]. Bandung: PT Medion; 2026 [dikutip 28 Nov 2026]. Tersedia dari: https://www.medion.co.id/en/info-medion/overview-of-poultry-disease-analysis-2025-disease-projection-2026/
3. Sunandar, Suandy I, Nurbiyanti N, Arief RA, Rachmawati AD, Pertela G, et al. Pola penggunaan anti mikrob pada peternakan mandiri ayam broiler di Kabupaten Bogor. Acta Vet Indones. 2024;12(1):83-90.
4. Wilcox CH, Anang A, Asmara IY, Mayasari N, Siahaan MN, Sandilands V. Factors affecting animal welfare on commercial broiler chicken farms in West Java, Indonesia. Anim Welf. 2025;34:e78. doi:10.1017/awf.2025.10052
5. Octopus Biosafety. FAQ: XO broiler robot [Internet] [dikutip 28 Nov 2026]. Tersedia dari: https://www.octopusbiosafety.com/en/faq/xo-en/
6. Badan Pusat Statistik Provinsi Jawa Barat. Populasi ternak unggas menurut kabupaten/kota dan jenis unggas di Provinsi Jawa Barat tahun 2023 [Internet]. Bandung: BPS Provinsi Jawa Barat; 2024 [dikutip 30 Nov 2026]. Tersedia dari: https://jabar.bps.go.id/id
7. Zulfan, Daud M, Ikram F. Performance comparison of broiler chickens reared in closed versus stage slatted-floor open-sided houses: a case study of broiler farmers under an inti-plasma partnership model in Indonesia. Acta Sci Anim Sci. 2025;48:e74435. doi:10.4025/actascianimsci.v48i1.74435
8. Amam, Harsita PA. Evaluasi usaha ternak ayam broiler sistem kemitraan inti plasma berbasis index performance (IP). Jurnal Peternakan. 2024;21(1):48-57.
9. Hukumonline. Besaran UMP dan UMK Jawa Barat 2026 [Internet]. 2026 Jan 2 [dikutip 29 Nov 2026]. Tersedia dari: https://www.hukumonline.com/berita/a/ump-dan-umk-jabar-2026-lt695805af72d43
10. Kementerian Keuangan RI. Peraturan Menteri Keuangan Nomor 72 Tahun 2023 tentang Penyusutan Harta Berwujud dan/atau Amortisasi Harta Tak Berwujud untuk Keperluan Perpajakan. Jakarta: Kementerian Keuangan; 2023.

---

## Hitungan Kata

Dihitung otomatis tanpa nomor sitasi dan sintaks gambar; isi tabel ikut dihitung.

| Bagian | Batas Template | Jumlah Kata |
| :--- | :-: | :-: |
| 1. Executive Summary | 500 | 386 |
| 2.1 Deskripsi permasalahan dan target pengguna | bagian dari 1.000 | 140 |
| 2.2 Solusi dan teknologi | 500 | 325 |
| 2.3 Arsitektur dan cara kerja | 250 | 145 |
| 2.4 Pasar, model bisnis, dan hilirisasi | 250 | 216 |
| **Total Bab 2** | **1.000** | **826** |
| 4.2 Peta jalan dan target TKT | 250 | 233 |

