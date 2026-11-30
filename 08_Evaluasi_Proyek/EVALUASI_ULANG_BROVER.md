# Evaluasi Ulang Proyek BROVER, Diperbarui 30 November 2026

**Lingkup:** seluruh berkas aktif proyek BROVER milik Tim Asprak untuk Hackathon Deep Tech UNJ 2026 jalur D-FARM, setelah sinkronisasi terhadap keputusan final tim per 28 November 2026, pembaruan 29 November 2026, dan penyempurnaan bisnis serta proposal 30 November 2026.

**Acuan pembanding:** `08_Evaluasi_Proyek/EVALUASI_OBJEKTIF_BROVER.md` sebagai baseline. Berkas baseline tidak diubah.

**Metode:**
- Setiap angka baru dicek ke sumber primer.
- Setiap gambar yang dirender ulang dilihat langsung.
- Teks SVG di-grep untuk pola lama.
- Rujukan gambar markdown diuji keberadaannya.
- Jumlah gambar di PDF dihitung dengan `pdfimages`.
- Semua tautan di laporan ini diuji dua kali.

**Gaya laporan:** tanpa tanda pisah, tanda petik, apostrof, simbol pasal, dan tanda kurung di luar sintaks tautan. Path berkas ditulis dalam format kode.

---

## 1. Ringkasan Putusan dan Peta Prioritas

**Pembaruan 29 November 2026:**
- Bahasa concept dibuat lebih alami. Pembelian Unit menggantikan istilah lama, label sumber singkat menggantikan label buatan AI, dan istilah teknis bahasa Inggris seperti *computer vision* tetap ditulis miring tanpa diterjemahkan paksa.
- Setiap asumsi bisnis kini punya dasar objektif di Tabel Dasar Asumsi concept Bab 9.2 C. Satu asumsi yang belum punya data, yaitu lama kunjungan perawatan 2 sampai 4 jam, ditulis sebagai rentang sensitivitas dan diukur saat pilot.
- Harga Pembelian Unit Rp11,5 juta dikonfirmasi tim dan diberi dasar harga di Bab 9.2 E.
- Titik impas lewat perbaikan FCR dan proyeksi adopsi 3 tahun ditambahkan di Bab 9.2 D dan 9.2 H.
- Komunikasi awal dengan kedua calon mitra uji sudah dilakukan. Izin pengambilan foto ditargetkan pada Bulan 1 dan kesepakatan uji coba tertulis pada Bulan 2. Rancangan evaluasi efek ditambahkan di Bab 9.6.
- Diagram disederhanakan. Kartu M1 sampai M3 di Gambar 08b diganti baris target akhir bulan.
- Draf proposal disusun di `09_Proposal/PROPOSAL_BROVER_DRAFT.md`.

**Pembaruan lanjutan 29 November 2026:**
- Putaran rover bawaan menjadi 3 kali sehari, yaitu pagi, siang, dan sore, dengan notifikasi ke HP ABK. Jam tidak lagi ditulis di dokumen. Dasarnya robot [Dennis dkk. 2020](https://doi.org/10.1080/00071668.2020.1759785) yang berjalan 3 kali sehari.
- Sensor udara mencatat 24 jam tanpa henti; putaran hanya untuk foto feses.
- Posisi sensor tidak lagi disebut di dokumen mana pun, karena panduan perakitan belum punya angka tinggi dudukan sensor. Laporan dan implementasi dibuat sama.
- BMC disederhanakan menjadi sembilan blok bernomor dengan pertanyaan penuntun. Biaya dibedakan menjadi modal unit, biaya variabel, dan biaya tetap. HKI dipindah ke *Key Resources*; tarif pendaftarannya kecil menurut [PP 45 Tahun 2024](https://peraturan.go.id/files/pp-no-45-tahun-2024.pdf).
- Proposal dibuat dari template resmi menjadi `09_Proposal/Proposal_BROVER_HackathonDeepTech2026.docx` dan PDF 14 halaman, tanpa data pribadi.

**Pembaruan ketiga 29 November 2026:**
- Jadwal rover diatur peternak. Tim hanya menyediakan jadwal bawaan, yaitu 3 putaran per hari setelah masa *brooding*, dan nilainya ditulis di satu tabel concept Fitur 1. Alasannya, kondisi *brooding* berbeda antara kandang tirai dan kandang tertutup menurut panduan Cobb 2021, sehingga hari mulai yang kaku tidak cocok untuk semua kandang.
- Komputer *edge* ditulis generik dengan kriteria minimal di concept Bab 8.1. `Orange Pi 3B` hanya tersisa sebagai acuan harga BOM dan HPP, label Gambar 05, dan kandidat saat ini di panduan Tahap 3. Sitasi papan dilepas dari proposal.
- Gantt 3 bulan disusun ulang dengan pola tangga: 17 kegiatan, ada pengadaan komponen, izin foto pada Bulan 1, kesepakatan uji coba pada Bulan 2, paling banyak 2 kegiatan bersamaan per orang, dan tanpa baris pendampingan atau manajemen proyek. Target akhir bulan dicek terhadap batang.
- Rumusan masalah ditulis ulang agar urgensinya terlihat, masing-masing dengan sumber: keputusan antibiotik tanpa dokter hewan, udara kandang di zona tidak nyaman, modal peternak kecil, dan harga ayam di bawah biaya produksi.
- Paragraf proposal menjorok 1,25 cm tanpa label di awal paragraf, setiap tabel diberi keterangan, dan kolom penanggung jawab memakai panggilan Reza, Daffan, dan Bu Atin.

**Pembaruan keempat 29 November 2026:**
- Penulisan jadwal purwarupa dan tahapan proyek tidak mengeksplisitkan nama bulan kalender, melainkan memakai Bulan 1, Bulan 2, dan Bulan 3 untuk masa *bootcamp* serta nama tahap untuk Demo Day, Business Matching, dan tahap hilirisasi. Dasar durasi tetap mengacu pada Buku Pedoman hal. 4.
- Di proposal, sensor ditulis dengan bahasa awam sesuai fungsinya, yaitu sensor suhu, kelembapan, dan sensor amonia, tanpa kode `SHT31` dan `SEN0567`. Baris 14 Gantt disamakan di concept, proposal, dan Gambar 08b menjadi kalibrasi sensor amonia.

**Pembaruan kelima 29 November 2026:**
- Rumusan masalah pada Bab 2.1 proposal dan Bab 3.3 concept ditulis langsung pada pokok pertanyaan masalah dan solusi tanpa mengulang kalimat latar belakang, mengikuti pola penulisan proposal ilmiah yang ringkas, dengan butir ketiga difokuskan pada kinerja skrining feses foto kamera rover di atas sekam dibanding foto HP.
- Frasa bukti rapi diganti menjadi bukti terstruktur pada proposal, concept, dan Gambar 07 BMC agar lebih presisi bagi juri.
- Bagian 2.2 Solusi dan Teknologi proposal ditulis ulang dengan bahasa ramah pembaca awam yang berfokus pada cara kerja BROVER berkeliling sesuai jadwal peternak, memotret kotoran yang ditemukan, memantau suhu, kelembapan, dan tren gas amonia, lalu mengirim data ke aplikasi website lewat arsitektur *edge-cloud* memakai `Orange Pi` atau `Raspberry Pi` tanpa menyebut seri papan maupun jadwal bawaan, dengan tahap awal kendali web nirkabel menuju otomatisasi. Seluruh simbol titik koma dan tanda kurung di luar sintaks gambar serta Daftar Pustaka dihilangkan dari proposal.
- Executive Summary proposal dan Ringkasan Eksekutif concept dirapikan dari enam paragraf terpecah menjadi empat paragraf mengalir, yaitu latar belakang masalah, konsep dan empat solusi *deeptech*, kebaruan serta paket, lalu target hasil akhir, dengan tanda aksen grave pada teks proposal dibersihkan.
- Skrip `build_docx.py` menambahkan properti antipecah baris tabel agar baris tabel tidak terpotong antarhalaman. PDF tetap 14 halaman dengan Executive Summary 480 dari batas 500 kata, Bab 2 berjumlah 992 dari batas 1.000 kata, dan Bab 4.2 berjumlah 246 dari batas 250 kata.

**Pembaruan keenam 30 November 2026:**
- Paket BROVER Saku, penamaan paket BROVER Kandang, dan layanan pascajual terpisah dihapus. BROVER diposisikan sebagai satu produk terpadu untuk dua segmen pelanggan, yaitu Peternak Menengah sampai Besar mulai 10.000 ekor dan Pembangun Kandang, dengan dua aliran pendapatan utama saja, yaitu Sewa per Siklus Rp750.000 per kandang minimal 6 siklus dibayar setelah panen dan Pembelian Unit Rp11,5 juta per unit bergaransi satu tahun. Foto HP dipertahankan hanya sebagai cadangan lokal melalui Wi-Fi rover dan diproses di komputer *edge* rover tanpa server ONNX terpisah.
- Sembilan blok BMC dirapikan dengan bahasa ringkas ramah pembaca awam: *Value Propositions* memakai Monitoring Kondisi Kandang 24 Jam, Jalan Tanpa Internet, Feses Dicek Terjadwal, Bayar Setelah Panen, dan Lapor ke Dokter Hewan tanpa SDG; *Customer Relationships* memakai Pendampingan Pasang, Notifikasi WhatsApp, dan Perawatan serta Laporan Siklus; *Channels* memakai Dispernakan Kabupaten Bandung Barat, Pembangun Kandang, dan TSO serta *poultry shop* tanpa Koperasi dan tanpa label B2B; *Key Resources* generik berbasis peran; *Key Partners* murni eksternal tanpa Prodi Biologi UNJ; dan *Revenue Streams* mencantumkan margin kontribusi sewa 81 sampai 92 persen serta margin kotor pembelian 19 sampai 39 persen.
- Mitra pemerintah diubah dari Kota Cimahi menjadi Dinas Perikanan dan Peternakan Kabupaten Bandung Barat atau Dispernakan Kabupaten Bandung Barat sesuai hasil wawancara lapangan awal bersama Ibu Nirowati selaku Fungsional Medik Veteriner Ahli Muda, sedangkan berkas panduan wawancara pra-pelaksanaan dihapus karena wawancara sudah selesai dan hasilnya langsung terintegrasi ke concept serta proposal. Upah teknisi dihitung ulang memakai UMK Kabupaten Bandung Barat 2026 sebesar Rp3.984.711 per bulan atau Rp23.033 per jam, populasi broiler wilayah menggunakan data 11,04 juta ekor dari [BPS Provinsi Jawa Barat](https://jabar.bps.go.id/id), ketahanan komponen selama umur ekonomis 4 tahun dirinci di concept Bab 8.3, simulasi ROI *What-If* berlabel hipotesis uji lapangan ditambahkan di Bab 9.2 D, dan saran kamera termal ditempatkan di riset lanjutan dengan rujukan [Giloh dkk. 2012](https://doi.org/10.3382/ps.2011-01497) serta [Bloch dkk. 2020](https://doi.org/10.1016/j.biosystemseng.2019.08.011).
- Bahasa titik impas di proposal disederhanakan menjadi 21 sampai 34 ekor terselamatkan atau kurang dari 0,4 persen populasi kandang 10.000 ekor, istilah udara diganti menjadi monitoring kondisi kandang, istilah pilot di proposal dan BMC diganti menjadi uji lapangan, singkatan WOAH Bab 6.5 di proposal diganti menjadi pedoman biosekuriti unggas Organisasi Kesehatan Hewan Dunia, dan sitasi proposal dirampingkan dari 38 menjadi 10 rujukan inti yang hanya diletakkan di Bab 1 Executive Summary dan Bab 2.4 Potensi Pasar dengan 0 sitasi di seluruh tabel.
- Status TKT subsistem sensor kondisi kandang pada Tabel 5 diperbarui menjadi 4 berdasarkan progres perakitan purwarupa lab tim yang sudah memuat sasis 4WD, motor, MOSFET, baterai dan BMS, mikrokontroler, `Raspberry Pi`, webcam, sensor jarak, serta sensor suhu dan kelembapan, dengan keterangan jujur bahwa sensor gas amonia dan dok menyusul; TKT sistem utuh tetap 3. Baris 15 Gantt 3 bulan diganti menjadi Evaluasi ulang, optimasi akurasi, dan uji ketahanan model INT8 di komputer *edge*. Urutan anggota tim diseragamkan di seluruh berkas dengan Dr. drh. Atin Supiyani, M.Si. sebagai Anggota Tim 1.
- Proposal dipadatkan dan dibangun ulang menjadi `09_Proposal/Proposal_BROVER_HackathonDeepTech2026.docx` dan PDF 13 halaman A4, dengan Executive Summary 386 kata atau 391 kata hitungan mentah Google Docs dari batas 500 kata, Bab 2 berjumlah 826 kata atau 872 kata hitungan mentah Google Docs termasuk judul subbab dan keterangan dari batas 1.000 kata, Bab 4.2 berjumlah 233 kata dari batas 250 kata, serta 10 rujukan Vancouver.

**Putusan singkat:** dokumen inti BROVER konsisten satu sama lain. Berkas yang diperiksa: concept, proposal, README, MEMORY, aturan agent, konteks tim, peta fitur, panduan IoT, TOP5, RCA, dan seluruh diagram.

Isinya sama untuk judul, empat fitur, model CV feses tunggal di komputer *edge*, satu produk dengan dua segmen dan dua aliran pendapatan Sewa per Siklus dan Pembelian Unit, angka BOM dan HPP, titik impas dan simulasi ROI hipotesis uji lapangan, jadwal rover, urutan tim, dan status TKT. Skema lama tidak lagi muncul sebagai klaim BROVER, yaitu:
- *Multi-Modal AI*;
- audio;
- Model fisik ayam;
- paket BROVER Saku dan penamaan paket BROVER Kandang;
- sewa antarfarm jangka pendek;
- ROI 498 persen sebagai klaim pasti.

Kelemahan terbesar yang tersisa bukan lagi soal dokumen, tetapi soal bukti lapangan:
- model CV feses belum dilatih;
- data uji lokal feses broiler di atas sekam belum ada;
- kesepakatan uji coba tertulis belum ditandatangani, dengan target Bulan 2;
- efek BROVER terhadap deplesi dan FCR belum diukur.

| No | Sisa Masalah | Rubrik Terdampak | Prioritas | Tindakan |
| :-: | :--- | :--- | :-: | :--- |
| 1 | Model CV feses belum dilatih dan data uji lokal belum ada, sehingga akurasi belum bisa diklaim | Kelayakan Teknis 20 persen | P0 | Latih detektor Apache-2.0 *baseline* sebelum M1 dan kumpulkan foto rover dan HP cadangan berpasangan sebelum M2 |
| 2 | Kesepakatan uji coba tertulis dengan Dispernakan Kabupaten Bandung Barat dan peternakan mitra belum ditandatangani, walau wawancara awal Ibu Nirowati dan komunikasi awal sudah dilakukan | Relevansi 25 persen, Bisnis 15 persen | P0 | Draf surat dan izin foto Bulan 1, tanda tangan kesepakatan Bulan 2 |
| 3 | Pengaruh BROVER terhadap kematian dan FCR belum diukur, sehingga titik impas dan simulasi ROI masih hipotesis pilot | Bisnis 15 persen | P1 | Jalankan rancangan evaluasi efek Bab 9.6: pembanding RHPP 3 sampai 6 siklus sebelumnya, luaran deplesi dan FCR, aturan keputusan terhadap titik impas |
| 4 | Lama kunjungan perawatan 2 sampai 4 jam belum punya data | Bisnis 15 persen | P2 | Catat lama kunjungan saat pilot lalu perbarui biaya variabel berbasis UMK Kabupaten Bandung Barat |
| 5 | `SEN0567` belum dipasang dan dikalibrasi serta ambang THI dan amonia belum divalidasi di kandang | Kelayakan Teknis 20 persen | P1 | Pasang sensor amonia dan dok, kalibrasi terhadap alat acuan, dan validasi ambang bersama Bu Atin |
| 6 | Respons ayam terhadap rover pada akhir siklus belum diuji di kandang tropis | Kelayakan Teknis 20 persen | P1 | Sesi pendek dengan kriteria berhenti dan pencatatan sentuhan |
| 7 | Perbandingan kinerja model pada foto kamera rover terhadap foto HP cadangan belum terukur | Kelayakan Teknis 20 persen | P1 | Uji model pada foto rover dan foto HP cadangan berpasangan lalu laporkan akurasi per sumber foto |
| 8 | Beban kerja dua anggota *Hacker* tetap tinggi walau jalur server Saku sudah dihapus | Tim 10 persen | P1 | Jadwal 12 minggu Bab 9.7 membatasi paling banyak 2 kegiatan bersamaan per orang; rakit mekanik, dok, dan kalibrasi dipegang Hikari |
| 9 | Rekam jejak anggota belum lengkap di seluruh profil tim | Tim 10 persen | P1 | Lengkapi prestasi, publikasi, dan proyek setiap anggota sebelum finalisasi unggah |

---

## 2. Status Setiap Temuan dan Rekomendasi Evaluasi Objektif

**Keterangan status:**
- **Selesai:** sudah diperbaiki di berkas.
- **Sebagian:** sebagian sudah dikerjakan.
- **Belum:** belum dikerjakan.
- **Digantikan:** temuan tidak relevan lagi karena keputusan tim menghapus fitur terkait.

### 2.1 Dua Belas Temuan Teratas

| No | Temuan Baseline | Status | Bukti Lokasi |
| :-: | :--- | :-: | :--- |
| 1 | Zenodo 5801834 ditulis berlabel YOLO | Selesai | Concept Bab 11 tabel A baris 2 menulis label PCR tanpa label YOLO. Tautan dataset di panduan IoT 02 dan 03 disamakan dengan Bab 11. |
| 2 | Judul memakai frasa deteksi dini | Selesai | Judul di concept Bab 1, `README.md`, `MEMORY.md`, `.agent/rules/hackathon-context.md`, dan `01_Context_Memory/01_TEAM_AND_CONSTRAINTS.md` memakai kata skrining |
| 3 | Model fisik bersandar pada ChickenVerse | Digantikan | Model fisik dihapus. Lihat tabel fitur dihapus di concept Bab 4 dan butir 3 Bab 1 peta fitur. |
| 4 | Batas hari ke-5 sampai 23 meniru Octopus XO | Selesai | Concept Fitur 1 memakai jadwal bawaan yang dimulai setelah masa *brooding* dan bisa diubah peternak. Batas hari ke-5 sampai 23 hanya disebut sebagai milik Octopus XO. |
| 5 | ROI 498 persen tanpa data efektivitas | Selesai | Concept Bab 9.2 D memakai titik impas. Gambar 09 baru menggantikan grafik lama yang diarsipkan. |
| 6 | Protokol rekam suara tidak meredam blower kandang | Digantikan | Audio dihapus dari lingkup. Riset mikrofon tetap menjadi pengembangan lanjutan di Bab 9.5 D. |
| 7 | Kecepatan AviSense dan cakupan uji Parajuli salah kutip | Selesai | Concept Bab 6 butir 5 menulis AviSense sekitar 0,05 m/s dan Parajuli hanya menguji 0,2, 0,4, dan 0,6 m/s |
| 8 | Dataset audio IceKhoffi terhitung dua kali | Digantikan | Audio dihapus. Dataset tersebut tidak lagi ada di Bab 11. |
| 9 | `SEN0567` kualitatif dibandingkan dengan ambang ppm | Selesai | Concept Bab 4 dan risiko R04 menampilkan tren per zona pada jam yang sama. Kalibrasi terhadap alat acuan dilakukan saat pilot. |
| 10 | Keselarasan mitra lemah | Selesai | Concept Bab 2 dan BMC Bab 9.1 menempatkan PT Zara sebagai calon mitra *bundling* dan pendukung pemantauan kesehatan dan lingkungan. PT Edura menjadi dukungan *in-kind* perakitan. |
| 11 | Indikator air, pakan, dan mortalitas harian hanya opsional | Selesai | Fitur F4 memuat tren harian deplesi, pakan, dan air dari catatan ABK. Lihat concept Bab 4 dan Gambar 04c. |
| 12 | Beban kerja dua anggota *Hacker* terlalu besar | Sebagian | Lingkup dipangkas menjadi model CV feses tunggal di komputer *edge*, audio dihapus, dan jalur server Saku dihapus per 30 November 2026. Penanggung jawab per minggu ada di Bab 9.7. Risiko tetap dipantau. |

### 2.2 Delapan Belas Rekomendasi

| No | Rekomendasi Baseline | Status | Bukti Lokasi |
| :-: | :--- | :-: | :--- |
| 1 | Ganti judul dan hapus frasa lama | Selesai | Grep Tahap 9: frasa lama hanya muncul sebagai catatan larangan atau penghapusan |
| 2 | Koreksi Bab 11A dan tautan dataset panduan IoT | Selesai | Concept Bab 11 dengan catatan audit per baris; panduan IoT 02 dan 03 bagian tautan |
| 3 | Ubah atau hapus Model fisik | Digantikan | Dihapus dari lingkup |
| 4 | Turunkan klaim audio | Digantikan | Dihapus dari lingkup |
| 5 | Ganti ROI dengan titik impas | Selesai | Concept Bab 9.2 D dan Gambar 09 |
| 6 | Koreksi angka yang tidak cocok sumber | Selesai | Koreksi AviSense, Parajuli, FPS Ultralytics, ChickenBoy, Octopus XO, nomor pasal ISO 8373, Hari Farm, dan konteks HPAI pada Pramuwidyatama. Hari Farm kini berlabel petelur di TOP5 dan RCA. |
| 7 | Rumuskan ulang keselarasan mitra | Selesai | Concept Bab 2 dan Bab 9.1 |
| 8 | Ganti tautan akar API BMKG | Selesai | Concept Bab 12 entri 73 memakai endpoint adm4 |
| 9 | Putuskan bentuk platform dengan data uji | Sebagian | Keputusan sudah ditulis: rover dengan dok dan sensor yang mencatat 24 jam. Data uji lapangan menunggu pilot. |
| 10 | Kumpulkan data uji lokal berlabel dokter hewan | Belum | Direncanakan di Bab 9.7 baris 8 dan milestone M2 |
| 11 | Panel tren air, pakan, dan deplesi | Sebagian | Sudah masuk rancangan F4; implementasi menunggu dasbor Tahap 2 |
| 12 | Aturan RH di atas 70 persen dan tren amonia | Sebagian | RH di atas 70 persen dinilai lewat THI; tren amonia per zona sudah dirancang; ambang divalidasi saat pilot |
| 13 | Validasi tabel Ross 308 | Selesai | Tabel Bab 4.2 dikoreksi terhadap dokumen Aviagen. Hari 3 menjadi 102 g, batas bawah tanpa dasar dihapus, dan nilai 1.675 g yang ternyata milik Cobb dipindahkan. |
| 14 | Detektor Apache-2.0 dan syarat `rknn-toolkit2` | Selesai | Concept Bab 5 dan Bab 11 tabel C; syarat lisensi `rknn-toolkit2` dicatat untuk dibaca sebelum komersialisasi |
| 15 | Sederhanakan arsitektur | Selesai | Model fisik ayam, pustaka audio, dan jalur server ONNX untuk BROVER Saku dihapus; seluruh inferensi foto rover dan foto HP cadangan berjalan lokal di komputer *edge* |
| 16 | Riset mikrofon tetap | Tetap P2 | Pengembangan lanjutan Bab 9.5 D |
| 17 | Kaji rel gantung | Tetap P2 | Pengembangan lanjutan Bab 9.5 D |
| 18 | Ukur waktu tunggu skrining sebelum memakai kata dini | Tetap P2 | Metrik pilot Bab 9.6 |

---

## 3. Audit Konsistensi Antarberkas

| Aspek | Nilai Acuan di Concept | Berkas yang Dicocokkan | Hasil |
| :--- | :--- | :--- | :--- |
| Judul | Sistem Inspeksi Multisensor Berbasis AI dan *Edge-Cloud* untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler | `README.md`, `MEMORY.md`, aturan agent, `01_TEAM_AND_CONSTRAINTS.md` | Sama |
| Fitur | F1 rover, F2 mikroklimat 24 jam, F3 CV feses, F4 dasbor | Diagram 03, 04a, 04b, 04c, panduan IoT 01 sampai 03, peta fitur | Sama |
| BOM dan HPP | 18 item, HPP Rp8.180.000 eceran dan Rp6.714.000 grosir | Concept Bab 8.2, 9.1, 9.2 C, `MEMORY.md`, Gambar 07 | Sama |
| Skema harga | Satu produk, 2 segmen, 2 aliran pendapatan: Sewa per Siklus Rp750.000 per kandang minimal 6 siklus dan Pembelian Unit Rp11,5 juta | Concept Bab 9.1 dan 9.2, proposal, `MEMORY.md`, aturan agent, Gambar 07 dan 09 | Sama |
| Titik impas | Sewa 21 sampai 34 ekor per siklus di kandang 10.000 ekor atau perbaikan FCR 0,004; Pembelian Unit 316 sampai 520 ekor selama 4 tahun | Concept Bab 9.2 D dan Bab 10, proposal, `MEMORY.md`, Gambar 07 dan 09 | Sama |
| Jadwal rover | Diatur peternak; bawaan 3 putaran foto feses per hari, pagi, siang, dan sore, setelah masa *brooding*; 0,07 sampai 0,1 m/s | Concept Fitur 1 dan Bab 6, panduan IoT 01 sampai 03, Gambar 04a dan 04b | Sama |
| Dataset | Zenodo 4628934 berlabel YOLO, Zenodo 5801834 berlabel PCR, Mendeley 8pnbzpt2k9, data uji lokal | Concept Bab 11, panduan IoT 02 dan 03 | Sama |
| Model | Detektor Apache-2.0 INT8 di NPU komputer *edge* untuk foto rover dan foto HP cadangan | Concept Bab 5, proposal, `MEMORY.md`, panduan IoT 02 dan 03, Gambar 03 dan 05 | Sama |
| TKT | Sistem utuh TKT 3, sensor udara 4 dengan sensor gas dan dok menyusul, target 6 akhir *bootcamp* dan 7 akhir program | Concept Bab 9.5 A, proposal Tabel 5, `MEMORY.md`, Gambar 06 | Sama |
| Jadwal 3 bulan | 17 baris kegiatan, Bulan 1 sampai Bulan 3, M1 sampai M3, baris 15 evaluasi ulang dan optimasi model INT8 di komputer *edge* | Concept Bab 9.7, proposal Tabel 7, Gambar 08b, dan tugas Bulan 1 sampai Bulan 3 di Gambar 08 | Sama |
| Urutan tim | Ketua Hikari, Anggota 1 Bu Atin, Anggota 2 Reza, Anggota 3 Arya, Anggota 4 Daffan | Concept Bab 1 dan 9.5 E, proposal Sampul dan Tabel 10, `MEMORY.md`, aturan agent, konteks tim | Sama |
| Rujukan | 103 entri Vancouver di Concept Bab 12, 10 rujukan inti di proposal hanya pada Bab 1 dan Bab 2.4 | Concept Bab 12, proposal Daftar Pustaka | Lengkap |

**Kekeliruan yang ditemukan dan diperbaiki selama audit ini:**
1. **Titik impas BROVER Saku tertulis 2 sampai 3 ekor.** Hitungannya Rp75.000 dibagi Rp36.200 sampai Rp22.700, yaitu 2,1 sampai 3,3 ekor. Pada nilai ayam terendah, tiga ekor belum menutup biaya paket. Angka dikoreksi di concept, `MEMORY.md`, dan Gambar 07 serta 09.
2. **Gambar 06 lama membagi kelompok TKT secara keliru**, yaitu riset dasar TKT 1 sampai 4. Materi resmi pengukuran TKT dari [LPPM Undip](https://lppm.undip.ac.id/wp-content/uploads/Materi-Sosialisasi-TRL1.pdf) membagi Riset Dasar TKT 1 sampai 3, Riset Terapan 4 sampai 6, dan Riset Pengembangan 7 sampai 9. Pita skala sekarang memakai jenis lingkungan uji, dan pembagian resmi ditulis di kaki gambar.
3. **Spanduk Gambar 06 lama menulis bahwa Rowe dkk. 2019 membuktikan sebagian besar alat berhenti di TKT 3 sampai 4.** Klaim itu tidak ada di sumber. Kalimat diganti sesuai abstrak [Rowe dkk. 2019](https://doi.org/10.3390/ani9090614).
4. **Gambar 05 lama memuat angka FPS YOLOv8n dan suhu *thermal runaway* yang tidak terverifikasi.** Gambar diganti tabel spesifikasi resmi dari:
   - [Orange Pi 3B](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-3B.html): NPU 0,8 TOPS;
   - [Orange Pi 5](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-5.html): NPU 6 TOPS;
   - [Luckfox Pico Ultra](https://www.luckfox.com/EN-Luckfox-Pico-Ultra?ci=502): NPU 1 TOPS INT8 dan RAM 256 MB;
   - [Raspberry Pi 4](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-product-brief.pdf): tanpa NPU.
5. **Gambar 04b lama mengaitkan kebijakan satu unit untuk satu kandang langsung ke WOAH.** Sekarang kebijakan itu ditulis sebagai SOP tim dengan protokol pemindahan unit.
6. **Panduan IoT 03 masih menautkan tutorial YOLOv8 dan repo Custom-YoloV8-NPU.** Keduanya diganti [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX). Panduan 03 juga masih memuat angka FPS dan suhu baterai yang tidak terverifikasi; keduanya sekarang mengikuti *datasheet* sel yang dibeli.

---

## 4. Kecocokan Judul dengan Isi, Frasa demi Frasa

| Frasa Judul | Isi Concept yang Mendukung | Status |
| :--- | :--- | :--- |
| BROVER | Nama merek. Kepanjangannya hanya ditulis di bagian filosofi. | Cocok |
| Sistem Inspeksi | Rover memotret feses di titik zona tetap sesuai jadwal yang diatur peternak, dengan unggah foto HP sebagai cadangan lokal | Cocok |
| Multisensor | Kamera, `SHT31`, `SEN0567`, sensor jarak, dan `INA219` pada satu platform. Istilah ini dipilih sesuai taksonomi [Baltrušaitis dkk. 2019](https://doi.org/10.1109/TPAMI.2018.2798607), karena AI hanya memakai satu modalitas, yaitu citra. | Cocok |
| Berbasis AI | Detektor CV feses berlisensi Apache-2.0 | Cocok, dengan klaim akurasi menunggu data uji lokal |
| *Edge-Cloud* | Seluruh inferensi foto rover dan foto HP cadangan berjalan lokal di komputer *edge* ber-NPU; server *cloud* menangani sinkronisasi dasbor, pemantauan antarkandang, arsip historis, dan laporan dokter hewan | Cocok |
| Skrining Gejala Penyakit | CV feses dan ceklis gejala pernapasan ABK, diakhiri triase tiga tombol oleh manusia | Cocok; tidak ada klaim diagnosis |
| Pemantauan Mikroklimat | Suhu, RH, dan tren amonia dicatat 24 jam terhadap standar umur Cobb dan Ross | Cocok |
| Kandang Ayam Broiler | Standar Cobb 500 dan Ross 308; data publik feses bukan broiler, sehingga data uji lokal wajib | Cocok, dengan catatan data |

**Catatan:** seluruh frasa judul kini berlaku penuh pada satu produk BROVER tanpa varian tanpa sensor, sehingga keselarasan antara judul, arsitektur, dan model bisnis lebih utuh.

---

## 5. Kartu Fitur: Apakah Setiap Klaim Punya Bukti

| Fitur | Klaim Utama | Bukti yang Dipakai | Penilaian |
| :--- | :--- | :--- | :--- |
| F1 Rover | Kecepatan 0,07 sampai 0,1 m/s dan jadwal bawaan yang dimulai setelah masa *brooding* | Robot RobôFrango di [da Rocha Balthazar dkk. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11011048/), AviSense di [Caliva dkk. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13696172/), dan cakupan uji [Parajuli dkk. 2020](https://doi.org/10.13031/trans.13644) | Cukup sebagai dasar desain awal. Batas akhir siklus tetap harus diuji di kandang mitra. |
| F1 Kamera | Satu kamera pada servo dua posisi cukup karena foto diambil saat berhenti | Keputusan rekayasa dengan alasan tertulis di concept Bab 8.1 | Masuk akal. Ketahanan servo di kandang belum diuji. |
| F2 Udara | `SEN0567` adalah indikator tren kualitatif | [Wiki DFRobot SEN0567](https://wiki.dfrobot.com/sen0567/) menulis *qualitative only* | Klaim sesuai sumber |
| F2 Standar umur | Suhu dan RH dibandingkan dengan tabel umur | [Panduan Cobb 2021](https://www.cobbgenetics.com/assets/Cobb-Files/Broiler-Guide_English-2021-min.pdf); tabel Ross dikoreksi terhadap dokumen Aviagen | Cukup. RH di atas 70 persen dinilai lewat THI. |
| F3 CV feses | Skrining feses abnormal dari foto rover dan HP | Data latih [Zenodo 4628934](https://zenodo.org/records/4628934) dan uji [Zenodo 5801834](https://zenodo.org/records/5801834). Sumber datanya ayam petelur, persilangan, dan lokal di Tanzania menurut [Machuve dkk. 2022](https://doi.org/10.3389/frai.2022.733345). Penurunan akurasi lintas domain terlihat di [Henomaly](https://github.com/RishitRai/Henomaly). | Belum ada bukti akurasi untuk broiler di atas sekam. Klaim dibatasi pada skrining sampai data uji lokal tersedia. |
| F4 Dasbor | Tren air, pakan, dan deplesi sebagai tanda masalah | Penurunan mendadak konsumsi air dapat menandakan masalah menurut [Edge dkk. 2025](https://doi.org/10.1016/j.japr.2024.100511); pola tiga tombol dari [aremyhens.fit](https://aremyhens.fit/) tanpa meniru skor 0 sampai 100 | Cukup sebagai dasar desain |
| F4 Cuaca | Cuaca luar dari BMKG tingkat desa dengan cadangan Open-Meteo | [Endpoint BMKG adm4](https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=31.71.03.1001) mengembalikan JSON prakiraan | Klaim sesuai sumber |

---

## 6. Bisnis

1. **Riset harga paket:** harga berbasis biaya tim dan titik impas peternak, karena pembanding tidak menayangkan harga publik. Contohnya BroilerX, yang laman harganya tidak memuat angka saat diakses 28 November 2026.

   Sumber harga ayam hidup dan pakan:
   - batas bawah Rp19.500 per kg mulai 15 Juli 2026 menurut [detikFinance 7 Juli 2026](https://finance.detik.com/berita-ekonomi-bisnis/d-8562724/alasan-harga-ayam-di-peternak-dipatok-paling-murah-rp-19-500-kg);
   - harga acuan Rp25.000 per kg menurut [Perbadan 6 Tahun 2024](https://peraturan.go.id/files/peraturan-bapanas-no-6-tahun-2024.pdf);
   - kondisi harga di bawah HPP peternak menurut [detikFinance 4 Oktober 2026](https://finance.detik.com/berita-ekonomi-bisnis/d-8691259/harga-ayam-di-kandang-anjlok-lagi);
   - harga pakan Rp7.882 sampai 9.754 per kg dari simulasi GPMT menurut [Kontan 19 September 2026](https://industri.kontan.co.id/news/harga-pakan-naik-peternak-ayam-hadapi-tekanan-margin).
2. **Tabel Dasar Asumsi concept Bab 9.2 C:** setiap asumsi biaya kini bersumber.
   - lama siklus 37 sampai 49 hari dari umur panen di kandang Indonesia ditambah istirahat kandang 10 sampai 14 hari menurut [Ross Broiler Management Handbook](https://aviagen.com/assets/Tech_Center/Ross_Broiler/Aviagen-ROSS-Broiler-Handbook-EN.pdf);
   - umur ekonomis 4 tahun dari Kelompok 1 [PMK 72 Tahun 2023](https://jdih.kemenkeu.go.id/api/download/46cededa-86ae-4cc9-93e5-b6bef8892074/2023pmkeuangan072.pdf);
   - upah teknisi Rp23.033 per jam dari UMK Kabupaten Bandung Barat 2026 sebesar Rp3.984.711 menurut [Hukumonline](https://www.hukumonline.com/berita/a/ump-dan-umk-jabar-2026-lt695805af72d43) dibagi 173 sesuai [PP 35 Tahun 2021](https://peraturan.go.id/files3/pp-no-35-tahun-2021_asli.pdf);
   - BBM Rp7.300 per kunjungan 40 km dari harga Pertalite menurut [RCTI+](https://www.rctiplus.com/news/detail/inews/5520365/daftar-harga-bbm-pertamina-19-november-2026-di-spbu-seluruh-indonesia) dan konsumsi Honda BeAT 60,6 km per liter WMTC menurut [detikOto](https://oto.detik.com/motor/d-7372757/spesifikasi-honda-beat-baru-pakai-keyless-konsumsi-bbm-60-km-l), dipakai 55 km per liter agar konservatif;
   - server Rp139.000 per bulan menurut [Biznet Gio NEO Lite](https://www.biznetgio.com/product/neo-lite);
   - stopkontak dok disediakan peternak sebagai syarat pemasangan.

   Lama kunjungan 2 sampai 4 jam belum punya data dan ditulis sebagai rentang sensitivitas.
3. **Titik impas dan simulasi ROI hipotesis:** nilai satu ekor terselamatkan Rp22.100 sampai Rp36.400, yaitu pendapatan panen dikurangi sisa pakan. FCR fase *grower* sampai *finisher* 1,61 dan deplesi normal 2,47 persen mengacu pada [Zulfan dkk. 2025](https://doi.org/10.4025/actascianimsci.v48i1.74435).

   Hasilnya:
   - Sewa per Siklus Rp750.000: impas apabila 21 sampai 34 ekor terselamatkan per siklus di kandang 10.000 ekor, atau di bawah 0,4 persen populasi dan setara 8,4 sampai 13,7 persen dari kematian normal 247 ekor;
   - Pembelian Unit Rp11,5 juta: impas apabila 316 sampai 520 ekor terselamatkan selama umur ekonomis 4 tahun atau sekitar 8 sampai 17 ekor per siklus;
   - lewat FCR: Sewa per Siklus impas bila FCR membaik 0,004 sampai 0,005 pada kandang 10.000 ekor, sedangkan selisih FCR kandang tertutup dan terbuka di Indonesia 0,21;
   - simulasi ROI *What-If* ditambahkan di concept Bab 9.2 D sebagai hipotesis uji pilot, yaitu potensi ROI 47 sampai 143 persen pada skenario 50 ekor terselamatkan atau 154 persen pada perbaikan FCR 0,01, dengan catatan tegas bahwa efek nyata BROVER baru diukur saat pilot.

   Mekanismenya didukung jurnal, misalnya biaya koksidiosis menurut [Blake dkk. 2020](https://doi.org/10.1186/s13567-020-00837-2), tetapi efek BROVER sendiri baru diukur saat pilot.
4. **Lama balik modal dan margin unit rover:**
   - biaya variabel Rp53.400 sampai 118.000 per unit per siklus dan total biaya operasional termasuk porsi server Rp57.900 sampai 140.400 per siklus;
   - kontribusi sewa Rp609.600 sampai 692.100 per siklus atau margin kontribusi operasional 81 sampai 92 persen;
   - balik modal unit 11,8 sampai 13,4 siklus untuk unit eceran Rp8,18 juta dan 9,7 sampai 11,0 siklus untuk unit grosir Rp6,71 juta;
   - modal kembali jauh sebelum umur ekonomis 4 tahun, yaitu 30 sampai 39 siklus;
   - biaya tetap satu teknisi penuh waktu berbasis UMK Kabupaten Bandung Barat 2026 dan server adalah Rp49,48 juta per tahun, sehingga titik impas operasional tim berada pada 10 sampai 15 unit aktif;
   - pajak, iuran BPJS pemberi kerja, dan margin kanal belum dihitung dan tercatat di concept.
5. **Pembelian Unit Rp11,5 juta:** dikonfirmasi tim. Dasarnya:
   - batas bawah biaya Rp8,5 sampai 9,4 juta, sehingga margin kotor 19 sampai 26 persen pada HPP eceran dan hingga 39 persen pada HPP grosir;
   - total sewa sepanjang umur alat 4 tahun Rp22,5 sampai 29,3 juta;
   - cicilan KUR 6 persen efektif tenor 36 bulan Rp349.000 per bulan menurut [Kontan 27 Januari 2026](https://nasional.kontan.co.id/news/pemerintah-gelontorkan-penyaluran-kredit-program-rp-332-triliun-pada-2026);
   - pembanding alat ukur amonia genggam Rp2.750.000 di [Tokopedia](https://www.tokopedia.com/dc-motor-shop/smart-sensor-ar8500-ammonia-monitor-gas-detector-alat-ukur-amonia-nh3) dan Octopus XO setara Rp402,7 sampai 684,7 juta dengan kurs [ECB](https://data.ecb.europa.eu/data/datasets/EXR/EXR.D.IDR.EUR.SP00.A).
6. **TAM, SAM, SOM, dan proyeksi adopsi 3 tahun:** TAM nasional 3,32 miliar ekor broiler per tahun dan SAM Jawa Barat 765,74 juta ekor per tahun termasuk Kabupaten Bandung Barat 11,04 juta ekor. Target SOM 3 tahun adalah 2 unit uji lapangan pada 2027, 8 sampai 11 unit pada 2028 bila LoI PT Zara terwujud, dan 10 sampai 15 unit pada 2029 sebagai ambang titik impas operasional tim. Angka 15 unit setara 0,29 persen produksi Jawa Barat per siklus, di bawah porsi *innovators* 2,5 persen.
7. **Konsistensi satu produk dan dua aliran pendapatan:** nama produk, isi fitur, 2 segmen pelanggan, harga Sewa per Siklus Rp750.000, Pembelian Unit Rp11,5 juta, dan cara tagih setelah panen sama di concept Bab 9.1, 9.2, dan Bab 10, proposal, `MEMORY.md`, aturan agent, serta Gambar 07 dan 09. Penagihan per siklus beralasan karena RHPP kemitraan terbit 3 sampai 7 hari setelah panen menurut [Amam dan Harsita 2024](https://ejournal.uin-suska.ac.id/index.php/peternakan/article/view/21188).
8. **Protokol pemindahan unit:** delapan langkah di concept Bab 9.2 G berdasar sumber berikut:
   - [WOAH Terrestrial Code](https://www.woah.org/en/what-we-do/standards/codes-and-manuals/terrestrial-code-online-access/) Bab 6.5 tentang pedoman biosekuriti unggas Organisasi Kesehatan Hewan Dunia: peralatan dibersihkan, didisinfeksi, dan dicatat;
   - [Hansson dkk. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12414267/): pembersihan bahan organik sebelum disinfeksi;
   - [Zhao dkk. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416347/): disinfektan berdaya rendah hampir tidak efektif terhadap ookista koksidia.

   Sewa antarfarm jangka pendek tetap dilarang.
9. **Catatan risiko bisnis:** modal armada sewa Rp6,7 sampai 8,2 juta per unit di muka tetap risiko terbesar tim. Pembelian Unit untuk mitra B2B mengubah kebutuhan modal itu menjadi pendapatan di muka.
10. **Evaluasi fokus satu produk, concept Bab 9.2 I:** paket BROVER Saku dihapus agar tim fokus pada satu produk berkeunggulan teknis jelas, yaitu konsistensi citra rover ditambah data mikroklimat lantai 24 jam, dan tidak memecah beban kerja dua *Hacker* ke jalur server ONNX terpisah. Dasarnya:
    - survei 100 peternak broiler menunjukkan pengetahuan tentang IoT, bukan kendala ekonomi, yang paling menentukan kesiapan adopsi menurut [Sutanto dkk. 2025](https://doi.org/10.1051/bioconf/202520104001), sehingga skema Sewa per Siklus tanpa belanja alat di muka menjadi jembatan adopsi utama;
    - titik impas sewa di kandang 10.000 ekor rendah, yaitu di bawah 0,4 persen populasi;
    - segmen peternak menengah dan besar serta mitra pembangun kandang memiliki profil kerugian wabah dan kapasitas bayar yang paling sesuai dengan rover.

    Kelemahannya kesediaan membayar peternak broiler belum diuji langsung. Karena itu tim merencanakan wawancara uji kesediaan membayar terhadap sekitar 10 peternak memakai *Price Sensitivity Meter* menurut Van Westendorp 1976 pada Bulan 2 sebelum Demo Day.

---

## 7. Kesiapan per Rubrik Juri dan Titik Serangan

Penilaian ulang concept dan proposal per rubrik Pedoman. Skor adalah estimasi internal tim pada skala 1 sampai 5, bukan skor resmi juri.

| Kriteria | Bobot | Skor Draf Pertama | Perbaikan Bersumber yang Sudah Dimasukkan | Skor Sekarang | Yang Masih Bisa Menaikkan Nilai |
| :--- | :-: | :-: | :--- | :-: | :--- |
| Kebaruan | 30 persen | 3 | Tabel posisi terhadap ChickenBoy, Octopus XO, BroilerX, dan Henomaly dari sumber resmi; celah data feses broiler di atas sekam menurut [Machuve dkk. 2022](https://doi.org/10.3389/frai.2022.733345); kebaruan dipadatkan menjadi tiga butir | 3,5 | Hasil awal model pada data publik dan foto lokal pertama |
| Relevansi | 25 persen | 3,5 | Kebutuhan PT Zara dari materi sosialisasi mitra hal. 11, data 11,04 juta ekor Kabupaten Bandung Barat, dan hasil wawancara awal Ibu Nirowati dari Dispernakan Kabupaten Bandung Barat masuk concept dan proposal | 4 | Wawancara pemilik dan ABK peternakan broiler mitra tentang kerugian dan kesediaan membayar |
| Kelayakan Teknis | 20 persen | 3 | Alasan target F1 0,80 dari penurunan akurasi lintas sumber; tabel tiga risiko teknis dan mitigasi; sensor 24 jam dan 3 putaran bawaan dengan dasar Dennis dkk. 2020; purwarupa lab awal sudah dirakit dan TKT sensor udara diperbarui secara jujur | 3,5 sampai 4 | Tautan video uji jalan dan rem 500 ms; pengukuran arus baterai dan kalibrasi sensor amonia |
| Pasar dan Bisnis | 15 persen | 4 | Fokus satu produk dengan 9 blok BMC matang, *Key Partners* murni eksternal, margin eksplisit, TAM-SAM-SOM, titik impas sederhana, simulasi ROI *What-If* berlabel hipotesis pilot, dan biaya berbasis UMK Kabupaten Bandung Barat 2026 | 4,5 | Kesediaan membayar yang diuji ke peternak broiler |
| Tim | 10 persen | 3 | TA Ketua Tim disebut di profil tim; urutan tim diseragamkan dengan Bu Atin sebagai Anggota Tim 1; peran dipertegas dan matriks tanggung jawab serta ritme manajemen proyek ditambahkan | 3,5 | Rekam jejak lengkap seluruh anggota |

**Total terbobot:** sekitar 3,3 dari 5 pada draf pertama, menjadi sekitar 3,85 setelah perbaikan dokumen, model bisnis, wawancara awal Dinas, dan perampingan sitasi proposal. Bila data wawancara peternak broiler, video purwarupa teruji, dan rekam jejak lengkap anggota masuk, perkiraannya di atas 4,0. Semua perbaikan di atas memakai sumber yang sudah diverifikasi; data yang belum ada tidak diisi.

| Serangan Juri | Jawaban yang Disiapkan |
| :--- | :--- |
| Dataset feses publik bukan broiler | Benar. Karena itu data uji lokal foto rover dan HP cadangan berpasangan berlabel dokter hewan menjadi syarat klaim akurasi, dan akurasi dilaporkan per sumber foto. |
| Mengapa rover, bukan CCTV | Foto feses perlu jarak dekat dan cahaya seragam di lantai. Udara dicatat 24 jam di dok dan per zona saat rover berkeliling. |
| Mengapa bawaannya 3 putaran sehari | Robot serupa dijalankan 3 kali sehari pada broiler komersial oleh Dennis dkk. 2020. Jadwal dan jamnya diatur peternak, dan putaran ditunda bila suhu di dok melewati ambang cekaman panas. |
| Ayam terganggu oleh rover | Putaran bawaan dimulai setelah masa *brooding*, kecepatan 0,07 sampai 0,1 m/s, dan ada kriteria berhenti sesi. Robot serupa sudah diuji sepanjang siklus oleh [Dennis dkk. 2020](https://doi.org/10.1080/00071668.2020.1759785) dan [Marin dkk. 2024](https://doi.org/10.1016/j.psj.2024.103710). |
| Sensor amonia murah tidak akurat | Ditampilkan sebagai tren kualitatif dan dikalibrasi terhadap alat acuan saat pilot |
| Apa bukti BROVER menurunkan kematian | Belum ada. Titik impas dan simulasi ROI *What-If* adalah hipotesis pilot. Rancangan evaluasi efek membandingkan deplesi dan FCR dengan RHPP siklus sebelumnya dan kandang pembanding, lalu memutuskan berdasarkan titik impas. |
| Dari mana angka biaya dan umur alat | Tabel Dasar Asumsi: UMK Kabupaten Bandung Barat 2026, PP 35 Tahun 2021, PMK 72 Tahun 2023, Ross Handbook, dan laman harga resmi. Satu-satunya angka tanpa data, lama kunjungan, ditulis sebagai rentang. |
| Mengapa Pembelian Unit Rp11,5 juta | Di atas batas bawah biaya Rp8,5 sampai 9,4 juta dengan margin kotor 19 sampai 39 persen, jauh di bawah total sewa sepanjang umur alat 4 tahun, dan cicilan KUR per siklusnya lebih rendah daripada sewa. |
| Apa beda dengan Octopus XO | Octopus XO adalah robot penggaru sekam selebar 80 cm dengan harga 20 sampai 34 ribu euro. BROVER berfokus pada skrining feses dan udara dengan skema sewa pascapanen atau pembelian unit lokal. |
| Rover menjadi pembawa patogen | SOP satu unit untuk satu kandang, sanitasi roda setiap putaran, dan protokol pemindahan unit delapan langkah berbasis pedoman biosekuriti unggas Organisasi Kesehatan Hewan Dunia |
| Kandang tanpa internet | Seluruh inferensi foto rover maupun foto HP cadangan serta pencatatan sensor 24 jam berjalan penuh di Wi-Fi lokal komputer *edge* tanpa sinyal internet kandang; sinkronisasi *cloud* dan laporan berjalan otomatis saat sinyal tersedia. |

---

## 8. Audit Gambar dan Diagram

| Gambar | Status | Catatan Teks dan Isi |
| :--- | :--- | :--- |
| 01 dan 02 Medion | Tidak diubah | Gambar asli sumber. Keterangan di concept menyebut grafik PCR mencampur broiler dan petelur. |
| 03 Arsitektur | Dirender ulang 30 November | Jalur tunggal komputer *edge* ber-NPU untuk foto rover dan foto HP cadangan; jalur server ONNX BROVER Saku dihapus; *cloud* untuk dasbor, arsip, cuaca BMKG, dan laporan dokter hewan |
| 04a Pola jalur | Tetap 29 November | Label zona Foto feses; subjudul sesuai jadwal peternak dan legenda dengan bawaan 3 kali sehari, tanpa jam; dok dengan sensor 24 jam |
| 04b Alur 4 tahap | Dirender ulang 30 November | Tahap 1 berisi Sensor Udara 24 Jam dan Putaran Foto Feses Terjadwal; foto HP cadangan lewat Wi-Fi lokal ke komputer *edge*; tanpa nama paket lama |
| 04c Alur pengguna | Dirender ulang 30 November | Alur satu produk BROVER dengan jalur utama rover dan cadangan lokal foto HP ke komputer *edge*; catatan harian ABK dan laporan dokter hewan |
| 04d Ilustrasi kit 4WD | Tetap dipakai | Foto referensi bentuk kit dari marketplace, bukan foto rover tim; keterangannya sudah menyebut ilustrasi |
| 05 Komputasi dan daya | Tetap 29 November | Tabel spesifikasi resmi papan komputasi dan daya PoC terhadap final; judul tanpa kata satu model; Orange Pi 3B diberi label acuan harga dan catatan kriteria minimal |
| 06 Peta jalan TKT | Dirender ulang 30 November | Kesepakatan mitra Dispernakan Kabupaten Bandung Barat masuk TKT 5 sampai 6; periode memakai tahap program dan Bulan 1 sampai 3; bukti TKT 7 berupa evaluasi deplesi dan FCR serta uji kamera termal dan navigasi di riset lanjutan |
| 07 BMC | Dirender ulang 30 November | Sembilan blok bernomor ringkas untuk satu produk BROVER: 2 segmen Peternak Menengah sampai Besar dan Pembangun Kandang, 2 aliran pendapatan Sewa per Siklus Rp750 ribu dengan margin 81 sampai 92 persen dan Pembelian Unit Rp11,5 juta dengan margin 19 sampai 39 persen, Monitoring Kondisi Kandang 24 Jam, Jalan Tanpa Internet, Feses Dicek Terjadwal, Bayar Setelah Panen, Lapor ke Dokter Hewan, Pendampingan Pasang, Notifikasi WhatsApp, *Key Partners* murni eksternal tanpa Prodi Biologi UNJ, serta biaya berbasis UMK Kabupaten Bandung Barat 2026 |
| 08 Jadwal 10 bulan | Dirender ulang 30 November | 13 baris bertangga memakai durasi tahap dan Bulan 1 sampai 3 tanpa bulan kalender, termasuk kesepakatan uji coba Bulan 2 bersama Dispernakan Kabupaten Bandung Barat dan LoI saat Business Matching |
| 08b Jadwal 3 bulan | Dirender ulang 30 November | 17 kegiatan pola tangga untuk Bulan 1 sampai Bulan 3; baris 14 kalibrasi sensor amonia; baris 15 diganti menjadi Evaluasi ulang, optimasi akurasi, dan uji ketahanan model INT8 di komputer *edge*; paling banyak 2 kegiatan bersamaan per orang |
| 09 Titik impas | Dirender ulang 30 November | Satu produk BROVER: grafik titik impas Sewa per Siklus 21 sampai 34 ekor dan Pembelian Unit 4 tahun, kartu titik impas lewat FCR 0,004, serta catatan simulasi ROI *What-If* hipotesis pilot dan balik modal unit 9,7 sampai 13,4 siklus |

- **Arsip gambar lama:**
  - Gambar 03 sampai 09 versi lama dan grafik 04 lama yang tidak dirujuk disimpan di `06_Project_Concept_BROVER/assets/history/2026-11-28_sebelum_sinkronisasi/` dengan README.
  - Tiga foto mikrofon disimpan di `07_IoT_Hardware_Guide/assets/history/`.
- **Grep teks SVG:** pola lama kosong, termasuk 1 Model, satu detektor, Rem Aman, luring, set uji, istilah pembelian lama, jam putaran, 2 putaran, setinggi ayam, dan tiang sensor.
- **Rujukan gambar markdown:** semuanya valid.
  - concept: 13
  - README: 13
  - TOP5: 37
  - RCA: 5
  - panduan IoT: 72
- **Jumlah gambar di PDF, dihitung dengan `pdfimages`:**
  - PDF TOP5: 37 objek gambar unik dalam 44 halaman. Gambar tabel yang tinggi terpotong ke beberapa halaman, sehingga objek yang sama muncul lebih dari sekali.
  - PDF RCA: 5 gambar dalam 22 halaman.
  - Kedua PDF dibuat dengan skrip baru `08_Evaluasi_Proyek/tools/md_to_pdf.py`, yang menunggu semua gambar termuat. PDF lama hanya memuat 6 gambar untuk TOP5 dan 3 gambar untuk RCA.

---

## 9. Sisa Risiko dan Perbaikan Berprioritas

| No | Perbaikan | Prioritas | Penanggung Jawab | Kriteria Selesai |
| :-: | :--- | :-: | :--- | :--- |
| 1 | Latih detektor Apache-2.0 *baseline* dan jalankan di `Raspberry Pi 4` | P0 | Arya | M1 akhir Bulan 1 |
| 2 | Kumpulkan data uji lokal foto rover dan HP cadangan berpasangan dengan label yang divalidasi dokter hewan | P0 | Arya dan Bu Atin | Jumlah sampel dan sebaran kelas dilaporkan |
| 3 | Tandatangani kesepakatan uji coba tertulis dengan Dispernakan Kabupaten Bandung Barat dan peternakan mitra | P0 | Hikari dan Bu Atin | Izin foto Bulan 1; dokumen bertanda tangan Bulan 2 |
| 4 | Ukur lama kunjungan perawatan saat pilot | P2 | Reza | Biaya variabel berbasis UMK Kabupaten Bandung Barat diperbarui dengan data nyata |
| 5 | Pasang sensor amonia serta dok, kalibrasi `SEN0567`, dan validasi ambang THI serta tren amonia saat pilot | P1 | Reza dan Bu Atin | Ambang divalidasi pada data kandang |
| 6 | Uji bak sekam, baterai, dan pencatatan 24 jam | P1 | Hikari dan Reza | M2 dan M3 tercapai |
| 7 | Ukur perbandingan akurasi foto kamera rover terhadap foto HP cadangan pada data uji lokal | P1 | Arya dan Daffan | Akurasi per sumber foto dilaporkan secara terbuka |
| 8 | Ukur selisih waktu peringatan sistem terhadap konfirmasi dokter hewan | P2 | Seluruh tim | Data pilot sebelum memakai kata dini |
| 9 | Sinkronkan salinan Google Docs dan empat gambar custom terhadap proposal versi 30 November | P0 | Hikari dan Daffan | Isi, 10 rujukan, 4 gambar custom, dan urutan tim sama 100 persen |
| 10 | Jalankan rancangan evaluasi efek saat pilot | P1 | Seluruh tim | Deplesi dan FCR dibandingkan dengan pembanding dan titik impas |
| 11 | Kirim rekam jejak anggota | P1 | Seluruh tim | Profil tim di proposal lengkap |

---

## 10. Tautan yang Diuji Dua Kali

Setiap tautan diuji dua kali dengan `08_Evaluasi_Proyek/tools/check_links.py` pada 29 November 2026. Tautan DOI yang berkode 403 atau 202 dicocokkan judulnya ke registri Crossref. Kolom verifikasi isi mencatat bagian sumber yang benar-benar dibaca.

### 10.1 Seluruh Tautan di Laporan Ini

| No | Tautan | Uji Pertama | Uji Ulang Kedua | Verifikasi Isi |
| :-: | :--- | :-: | :-: | :--- |
| 1 | [Dennis dkk. 2020](https://doi.org/10.1080/00071668.2020.1759785) | 403, registri DOI cocok | 403, registri DOI cocok | Crossref judul cocok. Abstrak Europe PMC: 1.597 Ross 308, robot dikemudikan manual 3 kali sehari, layak dioperasikan hari 3 sampai 37 dengan gangguan terbatas. |
| 2 | [PP 45 Tahun 2024](https://peraturan.go.id/files/pp-no-45-tahun-2024.pdf) | 200 | 200 | Teks PDF Lampiran IV.A: pencatatan ciptaan Rp200.000 per permohonan; desain industri untuk lembaga pendidikan Rp250.000 per desain. |
| 3 | [LPPM Undip](https://lppm.undip.ac.id/wp-content/uploads/Materi-Sosialisasi-TRL1.pdf) | 200 | 200 | PDF hal. 16: Riset Dasar TKT 1 sampai 3, Riset Terapan 4 sampai 6, Riset Pengembangan 7 sampai 9; definisi TKT 3 sampai 7. |
| 4 | [Rowe dkk. 2019](https://doi.org/10.3390/ani9090614) | 403, registri DOI cocok | 403, registri DOI cocok | Crossref: judul tinjauan PLF unggas cocok. |
| 5 | [Orange Pi 3B](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-3B.html) | 200 | 200 | Teks laman: RK3566, NPU 0,8 TOPS, RAM 2, 4, 8 GB. |
| 6 | [Orange Pi 5](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-5.html) | 200 | 200 | Laman resmi: RK3588S, NPU hingga 6 TOPS INT4, INT8, INT16, RAM 4, 8, 16 GB LPDDR4/4X, daya 5V 4A. |
| 7 | [Luckfox Pico Ultra](https://www.luckfox.com/EN-Luckfox-Pico-Ultra?ci=502) | 200 | 200 | Laman resmi: RV1106G3, NPU 1 TOPS INT8, RAM 256 MB DDR3L, eMMC 8 GB. |
| 8 | [Raspberry Pi 4](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-product-brief.pdf) | 200 | 200 | Product brief: BCM2711 4x Cortex-A72 1,8 GHz, RAM 1 sampai 8 GB LPDDR4, tanpa NPU, daya 5V 3A USB-C. |
| 9 | [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) | 200 | 200 | API GitHub: Apache-2.0. |
| 10 | [Baltrušaitis dkk. 2019](https://doi.org/10.1109/TPAMI.2018.2798607) | 202, registri DOI cocok | 202, registri DOI cocok | Crossref: judul survei dan taksonomi pembelajaran multimodal cocok. |
| 11 | [da Rocha Balthazar dkk. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11011048/) | 200 | 200 | Teks penuh: 0,04 dan 0,07 m/s. |
| 12 | [Caliva dkk. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13696172/) | 200 | 200 | Teks penuh Europe PMC: robot bergerak sekitar 0,05 m/s. |
| 13 | [Parajuli dkk. 2020](https://doi.org/10.13031/trans.13644) | 200 | 200 | Abstrak: kecepatan uji 0,2, 0,4, 0,6 m/s; jarak menghindar 83 sampai 110 cm. |
| 14 | [Wiki DFRobot SEN0567](https://wiki.dfrobot.com/sen0567/) | 200 | 200 | Teks wiki: Qualitative only, 1 sampai 300 ppm. |
| 15 | [Panduan Cobb 2021](https://www.cobbgenetics.com/assets/Cobb-Files/Broiler-Guide_English-2021-min.pdf) | 200 | 200 | Teks PDF: tabel suhu terhadap RH, sensor setinggi ayam, amonia di bawah 10 ppm. |
| 16 | [Zenodo 4628934](https://zenodo.org/records/4628934) | 200 | 200 | API Zenodo dan isi imgObjDet_Yolo.zip dihitung ulang di memori. |
| 17 | [Zenodo 5801834](https://zenodo.org/records/5801834) | 200 | 200 | API Zenodo: 4 arsip klasifikasi PCR, 1.255 citra, CC BY 4.0, ayam petelur, persilangan, dan lokal. |
| 18 | [Machuve dkk. 2022](https://doi.org/10.3389/frai.2022.733345) | 200 | 200 | Teks penuh: data dari ayam petelur, persilangan, dan lokal; Xception 98,24 persen tertinggi. |
| 19 | [Henomaly](https://github.com/RishitRai/Henomaly) | 200 | 200 | README: angka uji farm dan PCR, AGPL-3.0, kamera kandang tetap. |
| 20 | [Edge dkk. 2025](https://doi.org/10.1016/j.japr.2024.100511) | 200 | 200 | Abstrak OpenAlex: penurunan mendadak konsumsi air dapat menandakan masalah. |
| 21 | [aremyhens.fit](https://aremyhens.fit/) | 200 | 200 | Teks dasbor: Barn health 0/100 dan tiga tombol tindakan. |
| 22 | [Endpoint BMKG adm4](https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=31.71.03.1001) | 200 | 200 | Respons JSON prakiraan cuaca tingkat desa. |
| 23 | [detikFinance 7 Juli 2026](https://finance.detik.com/berita-ekonomi-bisnis/d-8562724/alasan-harga-ayam-di-peternak-dipatok-paling-murah-rp-19-500-kg) | 200 | 200 | Teks berita: harga ayam hidup di peternak paling murah Rp19.500 per kg, berlaku mulai 15 Juli. |
| 24 | [Perbadan 6 Tahun 2024](https://peraturan.go.id/files/peraturan-bapanas-no-6-tahun-2024.pdf) | 200 | 200 | Teks PDF: harga acuan daging ayam ras atau ayam hidup di produsen Rp25.000 per kg. |
| 25 | [detikFinance 4 Oktober 2026](https://finance.detik.com/berita-ekonomi-bisnis/d-8691259/harga-ayam-di-kandang-anjlok-lagi) | 200 | 200 | Teks berita: harga di kandang Rp21.000 sampai 22.000 per kg, HPP peternak Rp23.000 sampai 23.500 per kg. |
| 26 | [Kontan 19 September 2026](https://industri.kontan.co.id/news/harga-pakan-naik-peternak-ayam-hadapi-tekanan-margin) | 200 | 200 | Teks berita 19 September 2026: simulasi GPMT harga pakan Rp7.882 per kg Mei 2025 dan Rp9.754 per kg Agustus 2026. |
| 27 | [Ross Broiler Management Handbook](https://aviagen.com/assets/Tech_Center/Ross_Broiler/Aviagen-ROSS-Broiler-Handbook-EN.pdf) | 200 | 200 | Teks PDF: istirahat kandang yang dianjurkan untuk broiler 10 sampai 14 hari. |
| 28 | [PMK 72 Tahun 2023](https://jdih.kemenkeu.go.id/api/download/46cededa-86ae-4cc9-93e5-b6bef8892074/2023pmkeuangan072.pdf) | 200 | 200 | Teks PDF lampiran: harta berwujud bukan bangunan Kelompok 1 bermasa manfaat 4 tahun, termasuk komputer dan peranti elektronik. |
| 29 | [Hukumonline](https://www.hukumonline.com/berita/a/ump-dan-umk-jabar-2026-lt695805af72d43) | 200 | 200 | Teks berita 2 Januari 2026: UMK Kabupaten Bandung Barat 2026 Rp3.984.711 menurut Kepgub Jabar 561.7/Kep.862-Kesra/2025. |
| 30 | [PP 35 Tahun 2021](https://peraturan.go.id/files3/pp-no-35-tahun-2021_asli.pdf) | 200 | 200 | Teks resmi Pasal 32 ayat 2: upah sejam sama dengan 1/173 upah sebulan. |
| 31 | [RCTI+](https://www.rctiplus.com/news/detail/inews/5520365/daftar-harga-bbm-pertamina-19-november-2026-di-spbu-seluruh-indonesia) | 200 | 200 | Teks berita 19 November 2026: Pertalite Rp10.000 per liter. |
| 32 | [detikOto](https://oto.detik.com/motor/d-7372757/spesifikasi-honda-beat-baru-pakai-keyless-konsumsi-bbm-60-km-l) | 200 | 200 | Teks berita: konsumsi BBM Honda BeAT 60,6 km per liter menurut uji WMTC. |
| 33 | [Biznet Gio NEO Lite](https://www.biznetgio.com/product/neo-lite) | 200 | 200 | Laman harga resmi: VPS 2 vCPU 4 GB Rp139.000 per bulan. |
| 34 | [Zulfan dkk. 2025](https://doi.org/10.4025/actascianimsci.v48i1.74435) | 200 | 200 | Crossref judul cocok, terbit daring 3 Nov 2025, vol 48; Tabel 1: deplesi 2,47 dan 4,54 persen, FCR grower-finisher 1,61. |
| 35 | [Blake dkk. 2020](https://doi.org/10.1186/s13567-020-00837-2) | 200 | 200 | Crossref judul cocok; abstrak: biaya koksidiosis global sekitar 10,4 miliar pound pada harga 2016, setara 0,16 pound per ekor. |
| 36 | [Kontan 27 Januari 2026](https://nasional.kontan.co.id/news/pemerintah-gelontorkan-penyaluran-kredit-program-rp-332-triliun-pada-2026) | 200 | 200 | Teks berita 27 Januari 2026: bunga KUR 6 persen efektif per tahun menurut Permenko Perekonomian 1/2026. |
| 37 | [Tokopedia](https://www.tokopedia.com/dc-motor-shop/smart-sensor-ar8500-ammonia-monitor-gas-detector-alat-ukur-amonia-nh3) | 200 | 200 | Laman produk dicek 29 November 2026: Smart Sensor AR8500 Rp2.750.000. |
| 38 | [ECB](https://data.ecb.europa.eu/data/datasets/EXR/EXR.D.IDR.EUR.SP00.A) | 200 | 200 | Data ECB: kurs referensi 27 November 2026 Rp20.136,83 per euro. |
| 39 | [Amam dan Harsita 2024](https://ejournal.uin-suska.ac.id/index.php/peternakan/article/view/21188) | 200 | 200 | Teks artikel: dokumen RHPP umumnya dikeluarkan 3 sampai 7 hari setelah panen terakhir. |
| 40 | [WOAH Terrestrial Code](https://www.woah.org/en/what-we-do/standards/codes-and-manuals/terrestrial-code-online-access/) | 200 | 200 | Laman aktif berjudul Codes and Manuals WOAH. |
| 41 | [Hansson dkk. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12414267/) | 200 | 200 | Abstrak Europe PMC: pembersihan dan disinfeksi kandang. |
| 42 | [Zhao dkk. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416347/) | 200 | 200 | Teks penuh: disinfektan berdaya rendah hampir tidak efektif. |
| 43 | [BPS Provinsi Jawa Barat](https://jabar.bps.go.id/id) | 200 | 200 | Portal resmi BPS Provinsi Jawa Barat: data populasi broiler Kabupaten Bandung Barat 11.039.286 ekor pada publikasi 2024. |
| 44 | [Sutanto dkk. 2025](https://doi.org/10.1051/bioconf/202520104001) | 403, registri DOI cocok | 403, registri DOI cocok | Crossref judul dan abstrak cocok: 100 peternak broiler Malang Raya; pengetahuan IoT paling berpengaruh, koefisien 0,400, p 0,036; kendala ekonomi tidak signifikan. |
| 45 | [Marin dkk. 2024](https://doi.org/10.1016/j.psj.2024.103710) | 200 | 200 | Crossref judul cocok. Teks PMC11017054: robot 6,2 kg, hari 7 sampai 42, kepadatan maksimum 32 kg per m2, Cobb 500, Argentina. |
| 46 | [AvianAlert](https://github.com/farhan-439/avian_alert) | 200 | 200 | README: juara 1 Data Science Cornell Digital Agriculture Hackathon 2025, suara dan feses. |
| 47 | [Talingan](https://github.com/FadhlanHawali/Talingan-Android) | 200 | 200 | API GitHub dan README: produk IoT dan AI suara untuk penyakit pernapasan ayam, tanpa lisensi. |
| 48 | [Octopus XO](https://www.octopusbiosafety.com/en/faq/xo-en/) | 200 | 200 | Teks FAQ: 0,12 m/s, turun ke 0,04 m/s, hari 5 sampai sekitar 23, harga 20 sampai 34 ribu euro. |
| 49 | [Wilcox dkk. 2025](https://doi.org/10.1017/awf.2025.10052) | 200 | 200 | Abstrak OpenAlex dan Tabel 2 serta 3 dari lampiran lokal. |
| 50 | [Anwar Sani dkk. 2025](https://doi.org/10.1016/j.psj.2025.106010) | 200 | 200 | Crossref dan abstrak cocok; angka skor 0,28 tidak dicek ulang. |
| 51 | [Giloh dkk. 2012](https://doi.org/10.3382/ps.2011-01497) | 200 | 200 | Crossref judul cocok: korelasi suhu permukaan kulit broiler dengan suhu inti tubuh pada kamera termal, Poult Sci 2012. |
| 52 | [Bloch dkk. 2020](https://doi.org/10.1016/j.biosystemseng.2019.08.011) | 200 | 200 | Crossref judul cocok: pengukuran suhu broiler otomatis memakai kamera termal, Biosyst Eng 2020. |

### 10.2 Ringkasan Hasil Dua Kali Pengecekan

- **Jumlah tautan unik di laporan:** 52.
- **Uji pertama:** kode 200 sebanyak 48, kode 202 sebanyak 1, kode 403 sebanyak 3.
- **Uji ulang kedua:** kode 200 sebanyak 48, kode 202 sebanyak 1, kode 403 sebanyak 3.
- **Tautan yang kodenya berubah antarpengujian:** tidak ada.
- **Pembaruan 30 November 2026:** tautan 43 diganti ke BPS Provinsi Jawa Barat serta tautan 51 dan 52 ditambahkan untuk rujukan kamera termal riset lanjutan; ketiganya diuji dua kali dan berkode 200.
- **Penolakan bot:** semua tautan DOI berkode 403 atau 202 sudah dicocokkan judulnya di registri Crossref. Laman non-DOI berkode 403 dicatat apa adanya dan tidak dipakai sebagai satu-satunya bukti klaim.

---

## 11. Catatan Perubahan Peta Fitur dan Bukti

Berkas `08_Evaluasi_Proyek/PETA_FITUR_DAN_BUKTI_BROVER.md` hanya diubah pada bagian yang terdampak keputusan baru dan pada kekeliruan faktual:
1. **Bab 1:** butir 3, 7, 9, dan 11 sampai 14 diperbarui pada 30 November 2026 mengikuti penghapusan BROVER Saku dan penamaan BROVER Kandang, satu jalur inferensi komputer *edge*, wawancara awal Ibu Nirowati, serta rujukan riset lanjutan kamera termal.
2. **Bab 2:** baris F1 dan alur butir 3 diselaraskan ke satu produk tanpa jalur server Saku.
3. **Kartu F1:** cara kerja butir 5 dan batasan diperbarui untuk menempatkan foto HP sebagai cadangan lokal via Wi-Fi rover.
4. **Kartu F3:** cara kerja butir 1 dan 2 serta pekerjaan tim diselaraskan ke inferensi INT8 tunggal di komputer *edge*.
5. **Bab 7:** butir 6, 14, dan 16 diperbarui mengikuti satu produk, riset kamera termal, dan biaya berbasis UMK Kabupaten Bandung Barat 2026.
6. **Tabel 8.1 dan Bagian 8.2:** sekarang 83 tautan setelah penambahan Giloh dkk. 2012 dan Bloch dkk. 2020 yang keduanya berkode 200 pada dua pengujian.
7. **Koreksi faktual:** urutan penulis studi vaksinasi IB ditulis Quarles dan Kling, sesuai metadata Crossref.
8. **Pemeriksaan gaya:** `check_style.py` pada peta fitur menghasilkan TOTAL MASALAH 0.

---

## 12. Kesiapan Bagian Template Proposal

| Bagian Template | Batas | Sumber di Concept | Kesiapan |
| :--- | :--- | :--- | :--- |
| Sampul dan lembar pengesahan | Tidak ada | Bab 1 dan Bab 13 | Siap. Urutan tim sudah seragam dengan Bu Atin sebagai Anggota Tim 1; data pribadi diisi di salinan lokal. |
| Executive Summary | 500 kata | Ringkasan Eksekutif | Siap; proposal 386 kata atau 391 kata Google Docs dengan 5 sitasi inti |
| Deskripsi permasalahan dan target pengguna | Bagian dari 1.000 kata | Bab 2, 3.1 sampai 3.4 | Siap; proposal 140 kata, 0 sitasi di tabel |
| Solusi dan teknologi | 500 kata | Bab 4.1, 4.5, Bab 5 | Siap; proposal 325 kata untuk satu produk terpadu |
| Arsitektur dan cara kerja | 250 kata | Gambar 03, Bab 6, Bab 8.3, Bab 9.5 A | Siap; proposal 145 kata, Tabel 5 TKT sensor kondisi kandang 4 jujur |
| Pasar, model bisnis, dan hilirisasi | 250 kata | Bab 9.2 A sampai I dan 9.6 | Siap; proposal 216 kata dengan 5 sitasi pasar dan bisnis baru, total Bab 2 hanya 826 kata atau 872 kata Google Docs |
| Business Model Canvas | Tidak ada | Bab 9.1 dan Gambar 07 | Siap; 9 blok satu produk, 2 segmen, 2 aliran pendapatan, *Key Partners* eksternal, tanpa singkatan WOAH Bab 6.5 |
| Jadwal pengembangan purwarupa | Maksimal 3 bulan | Bab 9.7 dan Gambar 08b | Siap; 17 baris tangga dengan baris 15 evaluasi ulang model INT8 |
| Peta jalan dan target TKT | 250 kata | Bab 9.5 A dan B, Gambar 06 | Siap; proposal 233 kata |
| Target luaran dan indikator | Tidak ada | Bab 9.8 | Siap |
| Profil tim | Tabel | Bab 1 dan Bab 9.5 D dan E | Siap; urutan seragam dengan Bu Atin Anggota 1; lengkapi rekam jejak di salinan lokal |
| Lampiran portofolio | Tidak ada | Daftar periksa di Bab 13 | Disiapkan terpisah di luar repositori publik |
| Daftar pustaka | Gaya Vancouver | Bab 12, 103 entri | Siap; proposal memakai 10 rujukan inti sesuai urutan kutipan di Bab 1 dan Bab 2.4 |
| Berkas docx dari template resmi | Tidak ada | `09_Proposal/Proposal_BROVER_HackathonDeepTech2026.docx` dan PDF | Siap, 13 halaman A4; data pribadi dan tanda tangan hanya diisi di salinan lokal di luar repositori |

**Berkas wajib di luar isi proposal:**
- formulir pendaftaran;
- CV tim;
- pakta integritas;
- tautan foto atau video purwarupa;
- bukti Katsinov.

Semuanya tercatat di akhir Bab 13. Usulan video purwarupa: rover Tahap 1 berjalan lewat web, uji rem 500 ms, dan dasbor awal.

---

## 13. Keputusan yang Masih Terbuka untuk User

1. **Sinkronisasi salinan Google Docs dan 4 gambar custom Daffan:** perbarui salinan Google Docs lokal sesuai panduan sinkronisasi 30 November agar isi teks, 15 rujukan, 4 gambar custom, dan urutan tim identik dengan repositori.
2. **Rekam jejak anggota:** lengkapi prestasi, publikasi, dan proyek setiap anggota pada profil tim.
3. **Data peternakan broiler mitra:** tipe kandang dan skala populasi kandang uji coba tertulis Bulan 2.
4. **Berkas `*_tmp.html` TOP5 dan RCA:** dibuat ulang dengan path relatif dan tetap terlacak git. Perlu diputuskan apakah tetap disimpan atau dikeluarkan dari repositori.
5. **PDF SmartEars di `08_Evaluasi_Proyek/`:** tidak disentuh, tidak dipindah, dan tidak di-commit. Berkas ini berhak cipta Elsevier.
6. **Perubahan `.gitignore` yang belum di-commit:** mencakup pengecualian salinan lokal PDF Google Docs agar data pribadi aman; tidak ikut di-commit sampai user memutuskan.
