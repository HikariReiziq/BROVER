# Evaluasi Ulang Proyek BROVER, Diperbarui 29 November 2026

**Lingkup:** seluruh berkas aktif proyek BROVER milik Tim Asprak untuk Hackathon Deep Tech UNJ 2026 jalur D-FARM, setelah sinkronisasi terhadap keputusan final tim per 28 November 2026 dan pembaruan 29 November 2026.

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

**Putusan singkat:** dokumen inti BROVER konsisten satu sama lain. Berkas yang diperiksa: concept, README, MEMORY, aturan agent, konteks tim, peta fitur, panduan IoT, TOP5, RCA, dan seluruh diagram.

Isinya sama untuk judul, empat fitur, model CV feses, dua paket langganan dan Pembelian Unit, angka BOM dan HPP, titik impas, jadwal rover, dan status TKT. Skema lama tidak lagi muncul sebagai klaim BROVER, yaitu:
- *Multi-Modal AI*;
- audio;
- Model fisik ayam;
- sewa per siklus;
- beli sepaket tanpa langganan;
- ROI 498 persen.

Kelemahan terbesar yang tersisa bukan lagi soal dokumen, tetapi soal bukti lapangan:
- model CV feses belum dilatih;
- data uji lokal feses broiler di atas sekam belum ada;
- kesepakatan uji coba belum ditandatangani, dengan target Bulan 2;
- efek BROVER terhadap deplesi dan FCR belum diukur.

| No | Sisa Masalah | Rubrik Terdampak | Prioritas | Tindakan |
| :-: | :--- | :--- | :-: | :--- |
| 1 | Model CV feses belum dilatih dan data uji lokal belum ada, sehingga akurasi belum bisa diklaim | Kelayakan Teknis 20 persen | P0 | Latih detektor Apache-2.0 *baseline* sebelum M1 dan kumpulkan foto rover dan HP berpasangan sebelum M2 |
| 2 | Kesepakatan uji coba dengan Dinas Pangan dan Pertanian Kota Cimahi dan peternakan keluarga anggota belum ditandatangani, walau komunikasi awal sudah dilakukan | Relevansi 25 persen, Bisnis 15 persen | P0 | Draf surat dan izin foto Bulan 1, tanda tangan kesepakatan Bulan 2 |
| 3 | Pengaruh BROVER terhadap kematian dan FCR belum diukur, sehingga titik impas masih hipotesis | Bisnis 15 persen | P1 | Jalankan rancangan evaluasi efek Bab 9.6: pembanding RHPP 3 sampai 6 siklus sebelumnya, luaran deplesi dan FCR, aturan keputusan terhadap titik impas |
| 4 | Lama kunjungan perawatan 2 sampai 4 jam belum punya data | Bisnis 15 persen | P2 | Catat lama kunjungan saat pilot lalu perbarui biaya variabel |
| 5 | `SEN0567` belum dikalibrasi dan ambang THI serta amonia belum divalidasi di kandang | Kelayakan Teknis 20 persen | P1 | Kalibrasi terhadap alat acuan dan validasi ambang bersama Bu Atin |
| 6 | Respons ayam terhadap rover pada akhir siklus belum diuji di kandang tropis | Kelayakan Teknis 20 persen | P1 | Sesi pendek dengan kriteria berhenti dan pencatatan sentuhan |
| 7 | Jalur BROVER Saku bergantung pada akurasi foto HP | Kelayakan Teknis 20 persen, Bisnis 15 persen | P1 | Syarat sebelum BROVER Saku dirilis berbasis akurasi per sumber foto |
| 8 | Beban kerja dua anggota *Hacker* tetap tinggi walau lingkup dipangkas | Tim 10 persen | P1 | Jadwal 12 minggu Bab 9.7 membatasi paling banyak 2 kegiatan bersamaan per orang; rakit mekanik, dok, dan kalibrasi dipegang Hikari |
| 9 | Rekam jejak anggota belum tertulis di profil tim | Tim 10 persen | P1 | Kirim data prestasi, publikasi, dan proyek setiap anggota |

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
| 12 | Beban kerja dua anggota *Hacker* terlalu besar | Sebagian | Lingkup dipangkas menjadi model CV feses saja, audio dihapus, dan jalur Saku dibangun setelah inferensi rover berjalan. Penanggung jawab per minggu ada di Bab 9.7. Risiko tetap ada. |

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
| 15 | Sederhanakan arsitektur | Sebagian | Model fisik ayam dan pustaka audio dihapus; jalur Saku ditunda sampai inferensi rover berjalan |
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
| Harga paket | Saku Rp75.000, Kandang Rp750.000 per siklus, Pembelian Unit Rp11,5 juta | Concept Bab 9.1 dan 9.2, `MEMORY.md`, aturan agent, Gambar 07 dan 09 | Sama |
| Titik impas | Kandang 21 sampai 33 ekor, Saku 2,1 sampai 3,3 ekor | Concept Bab 9.2 D dan Bab 10, `MEMORY.md`, Gambar 07 dan 09 | Sama setelah koreksi Saku |
| Jadwal rover | Diatur peternak; bawaan 3 putaran foto feses per hari, pagi, siang, dan sore, setelah masa *brooding*; 0,07 sampai 0,1 m/s | Concept Fitur 1 dan Bab 6, panduan IoT 01 sampai 03, Gambar 04a dan 04b | Sama |
| Dataset | Zenodo 4628934 berlabel YOLO, Zenodo 5801834 berlabel PCR, Mendeley 8pnbzpt2k9, data uji lokal | Concept Bab 11, panduan IoT 02 dan 03 | Sama |
| Model | Detektor Apache-2.0, INT8 di NPU komputer *edge*, ONNX di server | Concept Bab 5, `MEMORY.md`, panduan IoT 02 dan 03, Gambar 03 dan 05 | Sama |
| TKT | Sistem utuh TKT 3, target 6 akhir *bootcamp* dan 7 akhir program | Concept Bab 9.5 A, `MEMORY.md`, Gambar 06 | Sama |
| Jadwal 3 bulan | 17 baris kegiatan, Bulan 1 sampai Bulan 3, M1 sampai M3 | Concept Bab 9.7, proposal 4.1, Gambar 08b, dan tugas Bulan 1 sampai Bulan 3 di Gambar 08 | Sama |
| Rujukan | 85 entri Vancouver di Bab 12, sitasi teks nama dan tahun | Concept Bab 12 | Lengkap |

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
| Sistem Inspeksi | Rover memotret feses di titik zona tetap sesuai jadwal yang diatur peternak; BROVER Saku memakai foto HP | Cocok |
| Multisensor | Kamera, `SHT31`, `SEN0567`, sensor jarak, dan `INA219` pada satu platform. Istilah ini dipilih sesuai taksonomi [Baltrušaitis dkk. 2019](https://doi.org/10.1109/TPAMI.2018.2798607), karena AI hanya memakai satu modalitas, yaitu citra. | Cocok |
| Berbasis AI | Detektor CV feses berlisensi Apache-2.0 | Cocok, dengan klaim akurasi menunggu data uji lokal |
| *Edge-Cloud* | Inferensi BROVER Kandang di komputer *edge* ber-NPU; BROVER Saku dan sinkronisasi data di server pusat | Cocok |
| Skrining Gejala Penyakit | CV feses dan ceklis gejala pernapasan ABK, diakhiri triase tiga tombol oleh manusia | Cocok; tidak ada klaim diagnosis |
| Pemantauan Mikroklimat | Suhu, RH, dan tren amonia dicatat 24 jam terhadap standar umur Cobb dan Ross | Cocok |
| Kandang Ayam Broiler | Standar Cobb 500 dan Ross 308; data publik feses bukan broiler, sehingga data uji lokal wajib | Cocok, dengan catatan data |

**Catatan:** kata multisensor dan *edge* berlaku penuh untuk BROVER Kandang. BROVER Saku adalah varian paket tanpa sensor rover, dan inferensinya berjalan di server. Judul menggambarkan sistem utuh. Batasan Saku dijelaskan di matriks paket concept Bab 4.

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
   - upah teknisi Rp23.645 per jam dari UMK Kota Cimahi 2026 menurut [Hukumonline](https://www.hukumonline.com/berita/a/ump-dan-umk-jabar-2026-lt695805af72d43) dibagi 173 sesuai [PP 35 Tahun 2021](https://peraturan.go.id/files3/pp-no-35-tahun-2021_asli.pdf);
   - BBM Rp7.300 per kunjungan 40 km dari harga Pertalite menurut [RCTI+](https://www.rctiplus.com/news/detail/inews/5520365/daftar-harga-bbm-pertamina-19-november-2026-di-spbu-seluruh-indonesia) dan konsumsi Honda BeAT 60,6 km per liter WMTC menurut [detikOto](https://oto.detik.com/motor/d-7372757/spesifikasi-honda-beat-baru-pakai-keyless-konsumsi-bbm-60-km-l), dipakai 55 km per liter agar konservatif;
   - server Rp139.000 per bulan menurut [Biznet Gio NEO Lite](https://www.biznetgio.com/product/neo-lite);
   - stopkontak dok disediakan peternak sebagai syarat pemasangan.

   Lama kunjungan 2 sampai 4 jam belum punya data dan ditulis sebagai rentang sensitivitas.
3. **Titik impas per paket:** nilai satu ekor terselamatkan Rp22.100 sampai Rp36.400, yaitu pendapatan panen dikurangi sisa pakan. FCR fase *grower* sampai *finisher* 1,61 dan deplesi normal mengacu pada [Zulfan dkk. 2025](https://doi.org/10.4025/actascianimsci.v48i1.74435).

   Hasilnya:
   - BROVER Kandang: 21 sampai 34 ekor per siklus, atau 4,2 sampai 13,7 persen dari kematian normal kandang tertutup 10.000 sampai 20.000 ekor;
   - BROVER Saku: 2,1 sampai 3,4 ekor per siklus;
   - lewat FCR: BROVER Kandang impas bila FCR turun 0,004 sampai 0,005 pada kandang 10.000 ekor, sedangkan selisih FCR kandang tertutup dan terbuka di Indonesia 0,21.

   Mekanismenya didukung jurnal, misalnya biaya koksidiosis menurut [Blake dkk. 2020](https://doi.org/10.1186/s13567-020-00837-2), tetapi efek BROVER sendiri baru diukur saat pilot.
4. **Lama balik modal unit rover:**
   - 11,8 sampai 13,5 siklus untuk unit eceran dan 9,7 sampai 11,1 siklus untuk unit grosir;
   - kontribusi Rp607.100 sampai 691.000 per siklus;
   - modal kembali jauh sebelum umur ekonomis 4 tahun, yaitu 30 sampai 39 siklus;
   - pajak, iuran BPJS pemberi kerja, dan margin kanal belum dihitung dan tercatat di concept.
5. **Pembelian Unit Rp11,5 juta:** dikonfirmasi tim. Dasarnya:
   - batas bawah biaya Rp8,5 sampai 9,4 juta, sehingga margin 19 sampai 26 persen pada HPP eceran;
   - total langganan sepanjang umur alat Rp22,5 sampai 29,3 juta;
   - cicilan KUR 6 persen efektif tenor 36 bulan Rp349.000 per bulan menurut [Kontan 27 Januari 2026](https://nasional.kontan.co.id/news/pemerintah-gelontorkan-penyaluran-kredit-program-rp-332-triliun-pada-2026);
   - pembanding alat ukur amonia genggam Rp2.750.000 di [Tokopedia](https://www.tokopedia.com/dc-motor-shop/smart-sensor-ar8500-ammonia-monitor-gas-detector-alat-ukur-amonia-nh3) dan Octopus XO setara Rp402,7 sampai 684,7 juta dengan kurs [ECB](https://data.ecb.europa.eu/data/datasets/EXR/EXR.D.IDR.EUR.SP00.A).
6. **Proyeksi adopsi 3 tahun:** 2 unit pilot pada 2027; 8 sampai 11 unit pada 2028 bila LoI PT Zara terwujud; 10 sampai 15 unit pada 2029, yaitu jumlah minimal agar biaya tetap satu teknisi dan server tertutup. Angka 15 unit setara 0,29 persen produksi Jawa Barat per siklus, di bawah porsi *innovators* 2,5 persen.
7. **Konsistensi kedua paket:** nama, isi, harga, dan cara tagih sama di concept Bab 9.1, 9.2, dan Bab 10, `MEMORY.md`, aturan agent, serta Gambar 07 dan 09. Penagihan per siklus beralasan karena RHPP kemitraan terbit 3 sampai 7 hari setelah panen menurut [Amam dan Harsita 2024](https://ejournal.uin-suska.ac.id/index.php/peternakan/article/view/21188).
8. **Protokol pemindahan unit:** delapan langkah di concept Bab 9.2 G berdasar sumber berikut:
   - [WOAH Terrestrial Code](https://www.woah.org/en/what-we-do/standards/codes-and-manuals/terrestrial-code-online-access/) Bab 6.5: peralatan dibersihkan, didisinfeksi, dan dicatat;
   - [Hansson dkk. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12414267/): pembersihan bahan organik sebelum disinfeksi;
   - [Zhao dkk. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416347/): disinfektan berdaya rendah hampir tidak efektif terhadap ookista koksidia.

   Sewa antarfarm jangka pendek tetap dilarang.
9. **Catatan risiko bisnis:** modal armada langganan Rp6,7 sampai 8,2 juta per unit di muka tetap risiko terbesar tim. Pembelian Unit untuk mitra B2B mengubah kebutuhan modal itu menjadi pendapatan di muka.
10. **Evaluasi strategi dua paket, concept Bab 9.2 I:** dua paket dipertahankan. Dasarnya:
    - segmen nyata berbeda, yaitu sekitar 40 persen pasokan dari peternak kecil dan menengah;
    - satu inti dijual dalam dua versi sesuai strategi *versioning* dari [Shapiro dan Varian 1998](https://store.hbr.org/product/versioning-the-smart-way-to-sell-information/98610);
    - survei 100 peternak broiler menunjukkan pengetahuan tentang IoT, bukan kendala ekonomi, yang paling menentukan kesiapan adopsi menurut [Sutanto dkk. 2025](https://doi.org/10.1051/bioconf/202520104001), sehingga Saku menjadi jalur coba;
    - titik impas kedua paket rendah.

    Kelemahannya kesediaan membayar belum diuji. Karena itu tim mewawancarai sekitar 10 peternak dengan *Price Sensitivity Meter* menurut Van Westendorp 1976 sebelum Demo Day.

---

## 7. Kesiapan per Rubrik Juri dan Titik Serangan

Penilaian ulang concept dan proposal per rubrik Pedoman. Skor adalah estimasi internal tim pada skala 1 sampai 5, bukan skor resmi juri.

| Kriteria | Bobot | Skor Draf Pertama | Perbaikan Bersumber yang Sudah Dimasukkan | Skor Sekarang | Yang Masih Bisa Menaikkan Nilai |
| :--- | :-: | :-: | :--- | :-: | :--- |
| Kebaruan | 30 persen | 3 | Tabel posisi terhadap ChickenBoy, Octopus XO, BroilerX, dan Henomaly dari sumber resmi; celah data feses broiler di atas sekam menurut [Machuve dkk. 2022](https://doi.org/10.3389/frai.2022.733345); kebaruan dipadatkan menjadi tiga butir | 3,5 | Hasil awal model pada data publik dan foto lokal pertama |
| Relevansi | 25 persen | 3,5 | Kebutuhan PT Zara dari materi sosialisasi mitra hal. 11 dan peran Dinas dari Renstra masuk tabel calon pengguna | 3,5 sampai 4 | Wawancara pemilik dan ABK peternakan mitra tentang praktik, kerugian, dan kesediaan membayar |
| Kelayakan Teknis | 20 persen | 3 | Alasan target F1 0,80 dari penurunan akurasi lintas sumber; tabel tiga risiko teknis dan mitigasi; sensor 24 jam dan 3 putaran bawaan dengan dasar Dennis dkk. 2020 | 3,5 | Tautan video uji jalan dan rem 500 ms; pengukuran arus baterai rover Tahap 1 |
| Pasar dan Bisnis | 15 persen | 4 | BMC ringkas dengan pertanyaan penuntun; definisi modal unit, biaya variabel, dan biaya tetap; HKI di *Key Resources* dengan tarif resmi; evaluasi dua paket bersumber dengan rencana uji kesediaan membayar | 4 sampai 4,5 | Kesediaan membayar yang diuji ke peternak |
| Tim | 10 persen | 3 | TA Ketua Tim disebut di profil tim; peran dipertegas dan matriks tanggung jawab serta ritme manajemen proyek ditambahkan | 3,5 | Rekam jejak anggota |

**Total terbobot:** sekitar 3,3 dari 5 pada draf pertama, menjadi sekitar 3,6 setelah perbaikan dokumen. Bila data wawancara, video purwarupa, dan rekam jejak dari tim masuk, perkiraannya sekitar 3,9. Semua perbaikan di atas memakai sumber yang sudah diverifikasi; data yang belum ada tidak diisi.

| Serangan Juri | Jawaban yang Disiapkan |
| :--- | :--- |
| Dataset feses publik bukan broiler | Benar. Karena itu data uji lokal foto rover dan HP berpasangan berlabel dokter hewan menjadi syarat klaim akurasi, dan akurasi dilaporkan per sumber foto. |
| Mengapa rover, bukan CCTV | Foto feses perlu jarak dekat dan cahaya seragam di lantai. Udara dicatat 24 jam di dok dan per zona saat rover berkeliling. |
| Mengapa bawaannya 3 putaran sehari | Robot serupa dijalankan 3 kali sehari pada broiler komersial oleh Dennis dkk. 2020. Jadwal dan jamnya diatur peternak, dan putaran ditunda bila suhu di dok melewati ambang cekaman panas. |
| Ayam terganggu oleh rover | Putaran bawaan dimulai setelah masa *brooding*, kecepatan 0,07 sampai 0,1 m/s, dan ada kriteria berhenti sesi. Robot serupa sudah diuji sepanjang siklus oleh [Dennis dkk. 2020](https://doi.org/10.1080/00071668.2020.1759785) dan [Marin dkk. 2024](https://doi.org/10.1016/j.psj.2024.103710). |
| Sensor amonia murah tidak akurat | Ditampilkan sebagai tren kualitatif dan dikalibrasi terhadap alat acuan saat pilot |
| Apa bukti BROVER menurunkan kematian | Belum ada. Titik impas adalah hipotesis pilot. Rancangan evaluasi efek membandingkan deplesi dan FCR dengan RHPP siklus sebelumnya dan kandang pembanding, lalu memutuskan berdasarkan titik impas. |
| Dari mana angka biaya dan umur alat | Tabel Dasar Asumsi: UMK Kota Cimahi, PP 35 Tahun 2021, PMK 72 Tahun 2023, Ross Handbook, dan laman harga resmi. Satu-satunya angka tanpa data, lama kunjungan, ditulis sebagai rentang. |
| Mengapa Pembelian Unit Rp11,5 juta | Di atas batas bawah biaya Rp8,5 sampai 9,4 juta, jauh di bawah total langganan sepanjang umur alat, dan cicilan KUR per siklusnya lebih rendah daripada langganan. |
| Apa beda dengan Octopus XO | Octopus XO adalah robot penggaru sekam selebar 80 cm dengan harga 20 sampai 34 ribu euro. BROVER berfokus pada skrining feses dan udara dengan paket per siklus yang dibayar setelah panen. |
| Rover menjadi pembawa patogen | SOP satu unit untuk satu kandang, sanitasi roda setiap putaran, dan protokol pemindahan unit delapan langkah |
| Kandang tanpa internet | BROVER Kandang berjalan penuh di Wi-Fi lokal. BROVER Saku mengantre foto sampai ada sinyal. |

---

## 8. Audit Gambar dan Diagram

| Gambar | Status | Catatan Teks dan Isi |
| :--- | :--- | :--- |
| 01 dan 02 Medion | Tidak diubah | Gambar asli sumber. Keterangan di concept menyebut grafik PCR mencampur broiler dan petelur. |
| 03 Arsitektur | Dirender ulang 29 November | Dua jalur Kandang dan Saku; kartu Sensor Udara 24 Jam; kartu jadwal putaran yang diatur peternak dan notifikasi; pill komputer *edge* generik |
| 04a Pola jalur | Dirender ulang 29 November | Label zona Foto feses; subjudul sesuai jadwal peternak dan legenda dengan bawaan 3 kali sehari, tanpa jam; dok dengan sensor 24 jam |
| 04b Alur 4 tahap | Dirender ulang 29 November | Tahap 1 berisi Sensor Udara 24 Jam dan Putaran Foto Feses Terjadwal; jadwal diatur peternak dengan notifikasi ke HP ABK |
| 04c Alur pengguna | Dirender ulang 29 November | Alur dua paket dan catatan harian ABK; istilah *offline*; jalur kandang di komputer *edge* |
| 04d Ilustrasi kit 4WD | Tetap dipakai | Foto referensi bentuk kit dari marketplace, bukan foto rover tim; keterangannya sudah menyebut ilustrasi |
| 05 Komputasi dan daya | Dirender ulang 29 November | Tabel spesifikasi resmi papan komputasi dan daya PoC terhadap final; judul tanpa kata satu model; Orange Pi 3B diberi label acuan harga dan catatan kriteria minimal |
| 06 Peta jalan TKT | Dirender ulang 29 November | Kesepakatan mitra masuk tahap TKT 5 sampai 6; periode memakai tahap program dan Bulan 1 sampai 3 tanpa bulan kalender; bukti TKT 7 berupa evaluasi deplesi dan FCR; butir pilot 1 sampai 2 siklus di kandang mitra |
| 07 BMC | Dirender ulang 29 November | Sembilan blok bernomor dengan pertanyaan penuntun, teks ringkas, biaya modal, variabel, dan tetap, HKI di *Key Resources*; *Value Propositions* Feses Dicek Terjadwal |
| 08 Jadwal 10 bulan | Dirender ulang 29 November | 13 baris bertangga memakai durasi tahap dan Bulan 1 sampai 3 tanpa bulan kalender, termasuk kesepakatan uji coba Bulan 2 dan LoI saat Business Matching |
| 08b Jadwal 3 bulan | Dirender ulang 29 November | 17 kegiatan pola tangga dengan pengadaan komponen untuk Bulan 1 sampai Bulan 3; baris 14 memakai kalibrasi sensor amonia; paling banyak 2 kegiatan bersamaan per orang; tanpa baris pendampingan dan manajemen proyek; target akhir bulan cocok dengan batang |
| 09 Titik impas | Dirender ulang 29 November | Angka model baru dan kartu titik impas lewat FCR menggantikan perbandingan 3 tahun |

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
| 2 | Kumpulkan data uji lokal foto rover dan HP berpasangan dengan label yang divalidasi dokter hewan | P0 | Arya dan Bu Atin | Jumlah sampel dan sebaran kelas dilaporkan |
| 3 | Tandatangani kesepakatan uji coba dengan dua calon mitra | P0 | Hikari dan Bu Atin | Izin foto Bulan 1; dokumen bertanda tangan Bulan 2 |
| 4 | Ukur lama kunjungan perawatan saat pilot | P2 | Reza | Biaya variabel diperbarui dengan data nyata |
| 5 | Validasi ambang THI dan tren amonia saat pilot | P1 | Reza dan Bu Atin | Ambang divalidasi pada data kandang |
| 6 | Uji bak sekam, baterai, dan pencatatan 24 jam | P1 | Hikari dan Reza | M2 dan M3 tercapai |
| 7 | Ukur akurasi foto HP sebelum merilis BROVER Saku | P1 | Arya dan Daffan | Akurasi per sumber foto dilaporkan |
| 8 | Ukur selisih waktu peringatan sistem terhadap konfirmasi dokter hewan | P2 | Seluruh tim | Data pilot sebelum memakai kata dini |
| 9 | Lengkapi draf proposal di `09_Proposal/` lalu buat docx | P0 | Hikari dan Daffan | Semua bagian template terisi dalam batas kata |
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
| 29 | [Hukumonline](https://www.hukumonline.com/berita/a/ump-dan-umk-jabar-2026-lt695805af72d43) | 200 | 200 | Teks berita 2 Januari 2026: UMK Kota Cimahi 2026 Rp4.090.568 menurut Kepgub Jabar 561.7/Kep.862-Kesra/2025. |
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
| 43 | [Shapiro dan Varian 1998](https://store.hbr.org/product/versioning-the-smart-way-to-sell-information/98610) | 200 | 200 | Laman katalog HBR: Shapiro dan Varian, Versioning: the smart way to sell information, November 1998; beberapa versi dari satu inti informasi untuk pelanggan berbeda. |
| 44 | [Sutanto dkk. 2025](https://doi.org/10.1051/bioconf/202520104001) | 403, registri DOI cocok | 403, registri DOI cocok | Crossref judul dan abstrak cocok: 100 peternak broiler Malang Raya; pengetahuan IoT paling berpengaruh, koefisien 0,400, p 0,036; kendala ekonomi tidak signifikan. |
| 45 | [Marin dkk. 2024](https://doi.org/10.1016/j.psj.2024.103710) | 200 | 200 | Crossref judul cocok. Teks PMC11017054: robot 6,2 kg, hari 7 sampai 42, kepadatan maksimum 32 kg per m2, Cobb 500, Argentina. |
| 46 | [AvianAlert](https://github.com/farhan-439/avian_alert) | 200 | 200 | README: juara 1 Data Science Cornell Digital Agriculture Hackathon 2025, suara dan feses. |
| 47 | [Talingan](https://github.com/FadhlanHawali/Talingan-Android) | 200 | 200 | API GitHub dan README: produk IoT dan AI suara untuk penyakit pernapasan ayam, tanpa lisensi. |
| 48 | [Octopus XO](https://www.octopusbiosafety.com/en/faq/xo-en/) | 200 | 200 | Teks FAQ: 0,12 m/s, turun ke 0,04 m/s, hari 5 sampai sekitar 23, harga 20 sampai 34 ribu euro. |
| 49 | [Wilcox dkk. 2025](https://doi.org/10.1017/awf.2025.10052) | 200 | 200 | Abstrak OpenAlex dan Tabel 2 serta 3 dari lampiran lokal. |
| 50 | [Anwar Sani dkk. 2025](https://doi.org/10.1016/j.psj.2025.106010) | 200 | 200 | Crossref dan abstrak cocok; angka skor 0,28 tidak dicek ulang. |

### 10.2 Ringkasan Hasil Dua Kali Pengecekan

- **Jumlah tautan unik di laporan:** 50.
- **Uji pertama:** kode 200 sebanyak 46, kode 202 sebanyak 1, kode 403 sebanyak 3.
- **Uji ulang kedua:** kode 200 sebanyak 46, kode 202 sebanyak 1, kode 403 sebanyak 3.
- **Tautan yang kodenya berubah antarpengujian:** tidak ada.
- **Penolakan bot:** semua tautan DOI berkode 403 atau 202 sudah dicocokkan judulnya di registri Crossref. Laman non-DOI berkode 403 dicatat apa adanya dan tidak dipakai sebagai satu-satunya bukti klaim.

---

## 11. Catatan Perubahan Peta Fitur dan Bukti

Berkas `08_Evaluasi_Proyek/PETA_FITUR_DAN_BUKTI_BROVER.md` hanya diubah pada bagian yang terdampak keputusan baru dan pada kekeliruan faktual:
1. **Bab 1:** butir 7 tentang servo dan dua peran foto HP; butir 11 diganti; butir 12 sampai 15 ditambah, berisi paket dan harga, jalur inferensi, model yang sama untuk rover dan HP, dan otomatisasi sebagai pengembangan lanjutan.
2. **Bab 2:** baris F1 dan alur butir 3.
3. **Kartu F1:**
   - cara kerja butir 2 dan 5;
   - servo `DS3218` seharga Rp215.000 masuk daftar alat;
   - batasan BROVER Saku;
   - pekerjaan tim untuk servo.
4. **Kartu F3:** cara kerja butir 1 dan 2, serta pekerjaan tim untuk foto berpasangan.
5. **Bab 7:** butir 2, 6, dan 15 diperbarui dengan tautan PIO, YOLOv5-CBAM, dan PoultryBot; butir 16 baru.
6. **Tabel 8.1:** baris 79 sampai 81 ditambah, masing-masing berkode 200 pada dua uji.
7. **Bagian 8.2:** sekarang 81 tautan.
   - Uji pertama: 67 berkode 200 dan 14 berkode 403.
   - Uji kedua: 66 berkode 200 dan 15 berkode 403.
8. **Koreksi faktual:** urutan penulis studi vaksinasi IB ditulis Quarles dan Kling, sesuai metadata Crossref.
9. **Pemeriksaan gaya:** `check_style.py` pada peta fitur menghasilkan TOTAL MASALAH 0.

---

## 12. Kesiapan Bagian Template Proposal

| Bagian Template | Batas | Sumber di Concept | Kesiapan |
| :--- | :--- | :--- | :--- |
| Sampul dan lembar pengesahan | Tidak ada | Bab 1 dan Bab 13 | Siap. Data pribadi diisi langsung di docx. |
| Executive Summary | 500 kata | Ringkasan Eksekutif, 464 kata | Siap; proposal 496 kata |
| Deskripsi permasalahan dan target pengguna | Bagian dari 1.000 kata | Bab 2, 3.1 sampai 3.4 | Siap, perlu diringkas |
| Solusi dan teknologi | 500 kata | Bab 4.1, matriks paket, 4.5, Bab 5 | Siap, perlu diringkas |
| Arsitektur dan cara kerja | 250 kata | Gambar 03, Bab 6, diagram blok 8.3, Bab 9.5 A | Siap |
| Pasar, model bisnis, dan hilirisasi | 250 kata | Bab 9.2 A sampai H dan 9.6 | Siap, termasuk proyeksi adopsi 3 tahun |
| Business Model Canvas | Tidak ada | Bab 9.1 dan Gambar 07 | Siap |
| Jadwal pengembangan purwarupa | Maksimal 3 bulan | Bab 9.7 dan Gambar 08b | Siap |
| Peta jalan dan target TKT | 250 kata | Bab 9.5 A dan B, Gambar 06 | Siap |
| Target luaran dan indikator | Tidak ada | Bab 9.8 | Siap |
| Profil tim | Tabel | Bab 1 dan Bab 9.5 D dan E | Siap; rekam jejak menunggu data anggota |
| Lampiran portofolio | Tidak ada | Daftar periksa di Bab 13 | Disiapkan terpisah, tidak disimpan di repositori publik |
| Daftar pustaka | Gaya Vancouver | Bab 12, 101 entri | Siap; proposal memakai 39 rujukan sesuai urutan kutipan |
| Berkas docx dari template resmi | Tidak ada | `09_Proposal/Proposal_BROVER_HackathonDeepTech2026.docx` dan PDF | Siap, 14 halaman; NIM, HP, email, tempat dan tanggal, serta tanda tangan diisi pada salinan di luar repositori |

**Berkas wajib di luar isi proposal:**
- formulir pendaftaran;
- CV tim;
- pakta integritas;
- tautan foto atau video purwarupa;
- bukti Katsinov.

Semuanya tercatat di akhir Bab 13. Usulan video purwarupa: rover Tahap 1 berjalan lewat web, uji rem 500 ms, dan dasbor awal.

---

## 13. Keputusan yang Masih Terbuka untuk User

1. **Rekam jejak anggota:** prestasi, publikasi, dan proyek setiap anggota untuk profil tim.
2. **Data peternakan mitra keluarga:** tipe kandang dan skala populasinya.
3. **Proposal:** tinjau docx dan PDF di `09_Proposal/`, lalu isi data pribadi pada salinan di luar repositori. Slot yang masih diisi tim: rekam jejak anggota dan tautan video purwarupa.
4. **Berkas `*_tmp.html` TOP5 dan RCA:** dibuat ulang dengan path relatif dan tetap terlacak git. Perlu diputuskan apakah tetap disimpan atau dikeluarkan dari repositori.
5. **PDF SmartEars di `08_Evaluasi_Proyek/`:** tidak disentuh, tidak dipindah, dan tidak di-commit. Berkas ini berhak cipta Elsevier.
6. **Perubahan `.gitignore` yang belum di-commit:** sudah ada sebelum sesi ini dan tidak ikut di-commit sampai user memutuskan.
