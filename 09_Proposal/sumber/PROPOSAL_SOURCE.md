# Draf Proposal BROVER untuk Hackathon Deep Tech UNJ 2026

> **Status draf:** berkas ini dibangun dari `sumber/PROPOSAL_SOURCE.md` dengan `python3 09_Proposal/sumber/build_proposal.py`. Ubah sumbernya lalu bangun ulang agar nomor sitasi tetap urut. Isi proposal mengikuti urutan template resmi panitia. Data pribadi seperti NIM, NIP, NIK, nomor HP, email, dan tanda tangan tidak ditulis di repositori publik, melainkan diisi pada salinan docx di luar repositori. Hitungan kata per bagian ada di akhir dokumen.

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
Populasi ayam broiler Indonesia mencapai 3,32 miliar ekor per tahun [@bps], dengan sekitar 40 persen pasokan berasal dari peternak kecil dan menengah yang mayoritas masih mengoperasikan kandang terbuka secara manual [@sumiati]. Di lapangan, penyakit klinis broiler didominasi CRD, colibacillosis, dan koksidiosis [@medion] yang kerap muncul sebagai koinfeksi [@hartady], namun keputusan pemberian antibiotik di peternakan mandiri hampir selalu diambil tanpa dokter hewan [@sunandar]. Tekanan mikroklimat tropis memperberat kerentanan tersebut: survei pada 14 peternakan di Jawa Barat menunjukkan 62 persen titik ukur berada pada zona THI *severe discomfort* dengan kelembapan rerata 81,9 persen [@wilcox], sementara paparan amonia 50 sampai 75 ppm menurunkan bobot akhir broiler 6 sampai 9 persen [@miles]. Di sisi ekonomi, harga ayam hidup di kandang per Oktober 2026 berada di bawah biaya produksi peternak [@detik_okt], sehingga solusi pemantauan harus terjangkau dan dibayar mengikuti siklus panen.

Menjawab permasalahan tersebut, BROVER hadir sebagai sistem inspeksi multisensor yang membantu peternak dan anak kandang memeriksa feses serta kondisi udara harian secara tercatat, membandingkannya dengan standar umur, lalu meneruskan bukti terstruktur ke dokter hewan tanpa mengklaim diagnosis. Solusi *deeptech* ini memadukan empat bagian utama. Pertama, Rover Inspeksi dikendalikan lewat web di Wi-Fi lokal sesuai jadwal yang diatur peternak, dengan bawaan pagi, siang, dan sore, lalu memotret feses di titik zona tetap memakai kamera pada servo dua posisi dan lampu LED seragam. Kedua, sensor suhu, kelembapan, dan sensor amonia di rover mencatat udara setiap menit selama 24 jam, baik saat parkir di dok maupun saat berkeliling. Ketiga, model *computer vision* feses berlisensi Apache-2.0 dikuantisasi INT8 dan berjalan di komputer *edge* ber-NPU agar inti sistem tetap bekerja tanpa internet. Keempat, dasbor web menampilkan standar umur Cobb 500 dan Ross 308, tren deplesi, pakan, dan air, triase tiga tombol, serta laporan satu klik ke dokter hewan.

Kebaruan BROVER terletak pada integrasi menyeluruh untuk kondisi kandang Indonesia: foto feses seragam di titik zona yang sama setiap hari, pencatatan udara 24 jam, penyusunan data uji lokal feses broiler di atas sekam yang belum tersedia pada data publik [@machuve], serta alur verifikasi dokter hewan. Dari sisi biaya, solusi ini jauh lebih terjangkau dibanding robot impor seperti Octopus XO seharga 20 sampai 34 ribu euro [@octopus]. Untuk menjangkau dua skala usaha, BROVER Saku berbasis foto HP ditawarkan seharga Rp75 ribu per siklus bagi peternak kecil, sedangkan BROVER Kandang dengan rover per kandang ditawarkan seharga Rp750 ribu per siklus atau Pembelian Unit Rp11,5 juta bagi peternak menengah dan besar. Biaya paket tertutup apabila 2,1 sampai 3,4 ekor ayam terselamatkan per siklus pada BROVER Saku, atau 21 sampai 34 ekor pada BROVER Kandang.

Sebagai target hasil akhir, pada akhir *bootcamp* Bulan 3 tim menargetkan purwarupa terintegrasi yang didemonstrasikan di lingkungan relevan pada target TKT 6, data uji lokal feses broiler berlabel dokter hewan, serta KPI terukur, didahului penandatanganan kesepakatan uji coba tertulis bersama Dinas Pangan dan Pertanian Kota Cimahi dan peternakan mitra pada Bulan 2. Selanjutnya, pada akhir tahap hilirisasi, tim menargetkan uji lapangan satu sampai dua siklus pada target TKT 7, evaluasi efek terhadap deplesi dan FCR, serta penyusunan draf HKI.
<!-- /WORDS -->

---

## 2. Substansi Inovasi

### 2.1. Deskripsi Permasalahan dan Target Pengguna

<!-- WORDS:s21 -->
Rumusan masalah yang dijawab BROVER adalah sebagai berikut:

1. Bagaimana merancang sistem inspeksi berbasis rover, *computer vision* feses, dan sensor udara 24 jam agar menghasilkan catatan harian terstandar untuk diverifikasi dokter hewan?
2. Bagaimana menjaga pemantauan suhu, kelembapan, tren amonia 24 jam, dan skrining feses tetap andal di kandang tanpa bergantung pada internet?
3. Seberapa andal kinerja skrining feses pada foto kamera rover di atas sekam dibandingkan dengan foto HP yang sudut dan pencahayaannya beragam?
4. Apakah biaya pemantauan BROVER per siklus tertutup oleh ayam yang terselamatkan atau perbaikan FCR dibanding siklus sebelumnya?

*Tabel 1. Calon pengguna dan kebutuhannya.*

| Pengguna | Kebutuhan | Paket |
| :--- | :--- | :--- |
| Peternak kecil 3.000 sampai 5.000 ekor, umumnya kandang terbuka | Murah dan tanpa perangkat | BROVER Saku |
| Peternak menengah dan besar mulai 10.000 ekor | Data per zona yang tetap tercatat tanpa internet | BROVER Kandang |
| Mitra pembangun kandang seperti PT Zara Propertifarm Indonesia | Peta jalannya menyebut AI dan IoT untuk pemantauan kesehatan ayam dan FCR [@zara] | Pembelian Unit |
| Dokter hewan, TSO, dan Dinas Pangan dan Pertanian Kota Cimahi lewat UPTD Puskeswan [@renstra] | Laporan dengan bukti terstruktur | Penerima laporan |
<!-- /WORDS -->

### 2.2. Solusi dan Teknologi

<!-- WORDS:s22 -->
BROVER adalah kendaraan beroda pembawa kamera dan sensor udara untuk membantu pekerja memeriksa kotoran ayam serta udara kandang setiap hari. Saat jadwal tiba, dasbor mengirim pengingat ke ponsel pekerja agar menyetir rover lewat layar web tanpa kabel, sesuai jadwal peternak dengan bawaan pagi, siang, dan sore setelah masa *brooding* [@cobb] [@dennis]. Rover memotret kotoran di titik zona yang sama agar gambar seragam, lalu parkir di dok sambil mencatat suhu, kelembapan, dan tren amonia 24 jam.

Agar tetap berjalan saat sinyal desa putus, BROVER menerapkan arsitektur *edge-cloud*. Komputer mini Raspberry Pi atau Orange Pi di rover mengolah foto dengan kecerdasan buatan dan menyimpan data lokal tanpa internet, lalu menyinkronkannya ke server *cloud* saat koneksi pulih. Untuk peternak kecil tanpa rover, BROVER Saku memproses foto ponsel di *cloud*.

*Tabel 2. Komponen deeptech.*

| Komponen | Peran di BROVER | Manfaat |
| :--- | :--- | :--- |
| *Computer vision* di *edge* | Model AI terbuka Apache-2.0 untuk menandai kotoran abnormal di komputer mini rover | Tetap jalan tanpa internet dan legal dijual |
| IoT dan sistem tertanam | Kendali gerak berem otomatis setengah detik, serta sensor suhu, kelembapan, dan amonia | Aman dekat ayam dan mencatat udara 24 jam |
| Robotika lapangan | Rover empat roda, kamera dua arah atas-bawah, dan dok pengisian | Foto seragam dan udara banyak zona dalam satu alat |
| Arsitektur *edge-cloud* | Orange Pi atau Raspberry Pi penyimpan lokal tersinkron ke *cloud* dan web | Data aman saat *offline*, laporan dan Saku mudah diakses |

*Tabel 3. BROVER dibanding cara konvensional.*

| Aspek | Cara Konvensional | BROVER |
| :--- | :--- | :--- |
| Pengamatan feses | Dilihat sekilas, tidak tercatat | Foto seragam per zona, ditandai AI, dan diarsipkan |
| Udara | Termometer dinding dibaca sesekali | Suhu, kelembapan, dan tren amonia tercatat 24 jam |
| Standar umur | Tabel kertas | Evaluasi otomatis ke standar Cobb 500 dan Ross 308 [@cobb] [@ross] |
| Laporan | Foto tercecer lewat pesan singkat | Paket bukti terstruktur satu klik |

*Tabel 4. Posisi terhadap solusi yang ada.*

| Solusi | Fungsi Menurut Sumber Resmi | Perbedaan BROVER |
| :--- | :--- | :--- |
| ChickenBoy [@chickenboy] | Robot di rel atas ayam dengan kamera dan sensor iklim, tanpa harga resmi | Tanpa rel dan dibayar per siklus |
| Octopus XO [@octopus] | Robot penggaru sekam pencatat iklim seharga 20 sampai 34 ribu euro | Fokus skrining feses, Rp750 ribu per siklus |
| BroilerX dan Chickin [@broilerx] | Kontrol iklim IoT dan pencatatan harian | Skrining feses per zona belum tersedia di laman resmi |
| Henomaly [@henomaly] | Kamera tetap untuk skrining feses | Akurasi turun ke 74,6 sampai 78,2 persen pada data PCR |

Kebaruan BROVER meliputi foto feses seragam dan udara 24 jam dalam satu alat, data uji lokal feses broiler di atas sekam berlabel dokter hewan yang belum tersedia di data publik [@machuve], serta evaluasi otomatis dengan verifikasi dokter hewan tanpa diagnosis. Batasannya, sensor amonia bersifat kualitatif [@dfrobot] sehingga ditampilkan sebagai tren, dan akurasi model dilaporkan terpisah untuk foto rover dan HP [@chidzi].
<!-- /WORDS -->

### 2.3. Arsitektur dan Cara Kerja Prototype

![Cara kerja sistem BROVER](../06_Project_Concept_BROVER/assets/03_arsitektur_sistem_brover.png)

*Gambar 1. Arsitektur dan cara kerja BROVER. Sumber: rancangan Tim Asprak.*

<!-- WORDS:s23 -->
BROVER bekerja dalam empat langkah.

1. **Ambil data:** sensor mencatat udara 24 jam dan rover memotret feses di titik zona sesuai jadwal. Pada BROVER Saku, peternak memotret feses dengan HP.
2. **Olah:** model CV feses berjalan di komputer *edge* untuk BROVER Kandang dan di server untuk BROVER Saku, sedangkan data udara dibandingkan dengan standar umur.
3. **Tampilkan:** dasbor menyajikan peringatan, tren harian, dan triase tiga tombol.
4. **Tindak lanjut:** ABK memeriksa zona, dan laporan satu klik dikirim ke dokter hewan hanya atas persetujuan peternak.

Tabel 5 mengacu pada Permenristekdikti Nomor 42 Tahun 2016 [@permen].

*Tabel 5. TKT per subsistem.*

| Subsistem | TKT Saat Ini | Akhir *Bootcamp* | Akhir Program |
| :--- | :-: | :-: | :-: |
| Gerak, kendali web, dan rem darurat, rover Tahap 1 sudah lulus uji | 4 | 6 | 7 |
| Dasbor web, versi awal sudah berjalan | 4 | 6 | 7 |
| Sensor udara 24 jam dan dok | 3 | 5 | 7 |
| CV feses, model belum dilatih | 3 | 5 | 6 sampai 7 |
| **Sistem utuh** | **3** | **6** | **7** |
<!-- /WORDS -->

### 2.4. Potensi Pasar, Model Bisnis, dan Rencana Hilirisasi

<!-- WORDS:s24 -->
Jawa Barat memproduksi 765,74 juta ekor broiler per tahun [@bps]. Target awal adalah peternak binaan Dinas Pangan dan Pertanian Kota Cimahi, peternakan mitra pilot, dan 6 farm mitra PT Zara di Bogor dengan 85.000 ekor. Model dan dasbor yang sama dijual dalam dua paket untuk dua segmen [@shapiro]. Survei 100 peternak broiler menunjukkan pengetahuan, bukan biaya, yang paling menentukan kesiapan adopsi IoT [@sutanto], sehingga BROVER Saku menjadi jalur coba sebelum BROVER Kandang.

Satu ekor ayam terselamatkan bernilai Rp22.100 sampai Rp36.400, yaitu harga ayam hidup [@detik_jul] [@perbadan] dikurangi sisa pakan pada FCR 1,61 [@zulfan] dan harga pakan GPMT [@gpmt]. BROVER Kandang impas bagi peternak pada 21 sampai 34 ekor per siklus atau perbaikan FCR sekitar 0,004 pada kandang 10.000 ekor. Tagihan dibayar setelah panen karena RHPP kemitraan terbit 3 sampai 7 hari setelah panen [@amam].

Biaya kunjungan tim dihitung dari UMK Kota Cimahi [@umk] per jam [@pp35] dan umur alat 4 tahun [@pmk], sehingga modal unit kembali dalam 9,7 sampai 13,5 siklus. Pembelian Unit berada di atas batas bawah biaya Rp8,5 sampai 9,4 juta, dan cicilan KUR [@kur] per siklusnya lebih rendah daripada langganan.

Hilirisasi dimulai dengan izin foto Bulan 1, wawancara harga sekitar 10 peternak dan kesepakatan uji coba tertulis Bulan 2, lalu pilot satu sampai dua siklus pada tahap hilirisasi. Tahun 2027 ditargetkan dua unit pilot, tahun 2028 delapan sampai sebelas unit bila LoI PT Zara terwujud, dan tahun 2029 sepuluh sampai lima belas unit agar tim impas, hanya 0,29 persen produksi Jawa Barat [@rogers].
<!-- /WORDS -->

---

## 3. Business Model Canvas

![Business Model Canvas BROVER](../06_Project_Concept_BROVER/assets/07_business_model_canvas_brover.png)

*Gambar 2. Business Model Canvas BROVER. Sumber: BPS 2025, paparan PT Zara dan PT Edura, riset harga 29 November 2026, dan olahan Tim Asprak.*

BMC dibaca dari kanan, yaitu untuk siapa dan nilai apa yang diberikan, lalu ke kiri, yaitu cara menghasilkannya, lalu ke bawah, yaitu biaya dan pendapatan [@osterwalder]. Isi setiap blok dirangkum pada Tabel 6.

*Tabel 6. Isi Business Model Canvas BROVER.*

| No | Blok | Pertanyaan Penuntun | Isi |
| :-: | :--- | :--- | :--- |
| 1 | *Customer Segments* | Untuk siapa? | Peternak kecil 3.000 sampai 5.000 ekor memakai BROVER Saku. Peternak menengah dan besar mulai 10.000 ekor memakai BROVER Kandang. Pembangun kandang seperti PT Zara memakai Pembelian Unit. |
| 2 | *Value Propositions* | Mengapa peternak memilih BROVER? | Udara kandang terpantau 24 jam terhadap standar umur. Feses dicek sesuai jadwal lewat foto seragam yang ditandai AI. Bukti terstruktur ke dokter hewan dalam satu klik. Tetap jalan tanpa internet dan dibayar setelah panen. |
| 3 | *Channels* | Lewat mana sampai ke peternak? | Uji lapangan bersama Dinas Pangan dan Pertanian Kota Cimahi, *bundling* bersama pembangun kandang, serta kanal TSO, *poultry shop*, dan koperasi. |
| 4 | *Customer Relationships* | Bagaimana pelanggan dijaga? | Pendampingan pasang dok, notifikasi dan grup WhatsApp, serta kunjungan dan laporan hasil per siklus agar kontrak diperpanjang. |
| 5 | *Revenue Streams* | Dari mana pendapatan? | BROVER Saku Rp75.000 per siklus, BROVER Kandang Rp750.000 per siklus minimal 6 siklus, dan Pembelian Unit Rp11,5 juta. |
| 6 | *Key Resources* | Apa yang dibutuhkan? | Tim TI ITS dan dokter hewan UNJ, model CV feses dan data uji lokal, armada unit rover, serta HKI berupa hak cipta perangkat lunak dan desain. |
| 7 | *Key Activities* | Apa yang dikerjakan tim? | Rakit dan uji unit, latih model, kunjungan perawatan dan sanitasi, serta pilot bersama dokter hewan. |
| 8 | *Key Partners* | Siapa yang membantu? | PT Edura Cipta Gemilang untuk dukungan *in-kind*, PT Zara Propertifarm Indonesia, dokter hewan dan Biologi UNJ, Dinas Pangan dan Pertanian Kota Cimahi, serta pemasok lokal. |
| 9 | *Cost Structure* | Biaya apa saja? | Modal unit, biaya variabel, dan biaya tetap, dijelaskan di bawah. |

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
| 1 | Rover Tahap 2: Raspberry Pi, servo kamera, LED, dudukan sensor | Reza | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| 2 | Pengadaan komponen Tahap 3 dan desain casing | Hikari, Daffan | ■ | ■ | ■ |  |  |  |  |  |  |  |  |  |
| 3 | Model *baseline* CV feses dari data publik, uji di Raspberry Pi | Arya | ■ | ■ | ■ | ■ |  |  |  |  |  |  |  |  |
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
| M1 | Akhir Bulan 1 | Servo kamera dan sensor tampil di dasbor, model *baseline* berjalan di Raspberry Pi |
| M2 | Akhir Bulan 2 | Rover lolos bak sekam lembap, model INT8 berjalan di komputer *edge*, kesepakatan uji coba tertulis |
| M3 | Akhir Bulan 3 | Video FPV di bawah 400 ms, rem aktif paling lama 500 ms, *runtime* minimal 3 jam, data sensor 24 jam minimal 95 persen lengkap, dan F1 per sumber foto dengan target 0,80 |
| M4 | Demo Day dan Business Matching | Demo alat dan LoI adopsi |
| M5 | Tahap hilirisasi, 4 bulan | Pilot satu sampai dua siklus, laporan evaluasi efek, draf HKI |

*Tabel 9. Risiko dan mitigasi.*

| Risiko Teknis | Mitigasi |
| :--- | :--- |
| Rover kandas di sekam lembap | Ban besar dan motor *metal-gear*, diuji di bak sekam Bulan 2 |
| Akurasi turun pada foto HP | Data uji berpasangan rover dan HP, Saku dirilis setelah akurasi terukur |
| Sensor amonia kualitatif | Ditampilkan sebagai tren dan dikalibrasi terhadap alat acuan saat pilot |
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
| Kesiapan adopsi | *Pitch deck*, BMC, kesepakatan uji coba tertulis, LoI adopsi | Dokumen bertanda tangan | Kesepakatan Bulan 2 dan LoI saat Business Matching |
| Pilot | Data satu sampai dua siklus penuh | Deplesi dan FCR dibandingkan dengan pembanding dan titik impas | Akhir tahap hilirisasi |

---

## 4. Profil Tim

| No | Nama Anggota | Program Studi atau Keahlian | Peran dalam Tim |
| :-: | :--- | :--- | :--- |
| 1 | M. Hikari Reiziq Rakhmadinta, Ketua | Teknologi Informasi ITS, bidang perancangan produk, konsep produk IoT, dan manajemen proyek. Sedang menyusun Tugas Akhir tentang deteksi objek feses ayam di perangkat *edge* | *Hustler*: perancangan produk dan konsep produk IoT, pengadaan dan perakitan perangkat keras, kemitraan, *pitching*, manajemen tim, administrasi |
| 2 | Ahmad Syauqi Reza, Anggota 1 | Teknologi Informasi ITS, bidang arsitektur sistem, IoT, website, dan *backend* | *Hacker*: arsitektur sistem, IoT dan firmware ESP32, website, *backend* Golang |
| 3 | Arya Bisma Putra Refman, Anggota 2 | Teknologi Informasi ITS, bidang *deep learning* dan *computer vision* | *Hacker*: CV feses, yaitu data, pelatihan, kuantisasi INT8, evaluasi, inferensi, dan server BROVER Saku |
| 4 | Aditya Reza Daffansyah, Anggota 3 | Teknologi Informasi ITS, bidang desain produk dan UI/UX | *Hipster*: desain UI/UX dasbor dan casing, BMC, proposal, wawancara harga |
| 5 | Dr. drh. Atin Supiyani, M.Si., Anggota 4 | Biologi UNJ, bidang fisiologi dan kesehatan hewan | Pakar domain veteriner: validasi biologi, yaitu validasi label data uji lokal, kamus gejala, ambang THI dan amonia, validasi klinis, dan etika uji lapangan |

Rekam jejak setiap anggota, yaitu prestasi, publikasi, dan proyek, **diisi tim**.

Hikari sebagai ketua bertindak sebagai manajer proyek. Tim rapat sinkronisasi ITS dan UNJ setiap minggu, menggelar demo internal setiap akhir bulan, mencatat tugas di GitHub, dan meninjau daftar risiko setiap minggu. Kehadiran *bootcamp* dan mentoring dijaga minimal 80 persen. Pembagian alur kerja dirangkum pada Tabel 11 dengan nama panggilan yang sama seperti Tabel 7.

*Tabel 11. Matriks tanggung jawab tim.*

| Alur Kerja | Penanggung Jawab Utama | Pendukung |
| :--- | :--- | :--- |
| Produk dan konsep produk IoT, pengadaan, serta rakit perangkat keras | Hikari | Reza |
| Arsitektur sistem, firmware, website, dan *backend* | Reza | Daffan untuk desain UI |
| *Computer vision* feses dan server BROVER Saku | Arya | Bu Atin untuk validasi label |
| Validasi biologi dan etika uji lapangan | Bu Atin | Hikari |
| Kemitraan, *pitching*, dan administrasi | Hikari | Daffan |
| Desain, BMC, proposal, dan wawancara harga | Daffan | Hikari |

---

## 5. Lampiran

Portofolio ketua dan anggota tim dilampirkan pada salinan docx di luar repositori. Berkas wajib lain yang disiapkan terpisah:
- formulir pendaftaran
- kartu identitas atau KTM
- pakta integritas
- tautan foto atau video purwarupa, **diisi tim**, yaitu rover Tahap 1 berjalan lewat web, uji rem darurat 500 ms, dan dasbor awal
- hasil pengisian Katsinov.

---

## 6. Daftar Pustaka

<!-- REFS -->
