# MEMORY: Single Source of Truth Proyek `BROVER` (Tim `Asprak`)

> **WAJIB DIBACA PERTAMA KALI** oleh setiap anggota tim maupun AI agent pada sesi baru sebelum membaca file lain atau melakukan perubahan di repository ini.  
> **ATURAN WAJIB:** Setiap perubahan pada repository **WAJIB** dicatat di [`HISTORY.md`](./HISTORY.md), dan apabila ada keputusan teknis/produk/tim yang berubah, **WAJIB** diperbarui juga pada file `MEMORY.md` ini.  
> **Pembaruan terakhir:** 30 November 2026, penghapusan paket `BROVER Saku` dan label paket `BROVER Kandang` (fokus 1 produk `BROVER`, 2 segmen: **Peternak Menengah–Besar ≥10.000 ekor** & **Pembangun Kandang**, 2 aliran pendapatan: **Sewa per Siklus Rp750 ribu** & **Pembelian Unit Rp11,5 juta** tanpa layanan pascajual terpisah), penyempurnaan BMC 9 blok (istilah **Monitoring Kondisi Kandang 24 Jam**, **Jalan Tanpa Internet**, **Feses Dicek Terjadwal**, **Bayar Setelah Panen**, **Lapor ke Dokter Hewan**, **Pendampingan Pasang**, **Notifikasi WhatsApp**, *Key Partners* eksternal murni tanpa Prodi Biologi UNJ, tanpa SDG/B2B/Koperasi), koreksi mitra ke **Dispernakan Kabupaten Bandung Barat** + **UMK KBB 2026 (`Rp3.984.711/bulan`)** + integrasi hasil wawancara awal **Ibu Nirowati** (panduan wawancara lama dihapus karena wawancara sudah selesai), penyeragaman urutan tim (**Bu Atin = Anggota Tim 1**), TKT sensor kondisi kandang `4` secara jujur, penggantian baris 15 Gantt, bahasa awam `uji lapangan` & biosekuriti (tanpa `WOAH Bab 6.5` di proposal), serta perampingan sitasi proposal dari 38 menjadi **10 rujukan inti** (**0 sitasi di tabel**). Rincian audit ada di [`EVALUASI_ULANG_BROVER.md`](./08_Evaluasi_Proyek/EVALUASI_ULANG_BROVER.md).

---

## 1. Identitas Proyek & Tim Terkunci

- **Kompetisi:** Hackathon Deep Tech UNJ 2026, Jalur Pangan **`D-FARM UNJ`**, *Focus Challenge* **Smart Poultry Production** (Pedoman hal. 2; portal menulis *Smart Egg Production*).
- **Judul Final Proyek:**
  > **`BROVER: Sistem Inspeksi Multisensor Berbasis AI dan Edge-Cloud untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler`**
  > Kepanjangan merek `BROVER` = *Broiler Inspection & Health Rover*, hanya ditulis di bagian filosofi. Kata kunci produk adalah **skrining**; kata *deteksi dini*, *multi-modal*, dan *prediksi* tidak dipakai.
- **Nama Tim:** **Asprak** (`5/5` anggota: 4 mahasiswa Teknologi Informasi **ITS** + 1 dosen aktif Biologi **UNJ**; syarat minimal 1 dosen aktif UNJ **TERPENUHI**). Institusi di sampul proposal: **Institut Teknologi Sepuluh Nopember dan Universitas Negeri Jakarta**.
  - **Urutan Seragam (Sampul, Lembar Pengesahan, Profil Tim, Concept):**
    1. **M. Hikari Reiziq Rakhmadinta**, **Ketua Tim**, *Hustler* (TI ITS): perancangan produk dan konsep produk IoT, pengadaan dan perakitan perangkat keras, kemitraan, *pitching*, manajemen tim dan proyek, administrasi.
    2. **Dr. drh. Atin Supiyani, M.Si.**, **Anggota Tim 1**, Pakar Domain Veteriner (Dosen Biologi UNJ, Fisiologi & Kesehatan Hewan): validasi biologi dan klinis produk, validasi data feses serta standar lingkungan kandang, dan pendampingan etika uji lapangan. OPG dan aturan RH tropis tidak dipakai; RH di atas 70 persen dinilai lewat THI.
    3. **Ahmad Syauqi Reza**, **Anggota Tim 2**, *Hacker* (TI ITS): arsitektur sistem, IoT dan firmware `ESP32`, website `Next.js` PWA, *backend* `Golang`.
    4. **Arya Bisma Putra Refman**, **Anggota Tim 3**, *Hacker* (TI ITS): *deep learning* dan *computer vision* feses: data, pelatihan, kuantisasi INT8, evaluasi per sumber foto, serta optimasi dan uji ketahanan inferensi di perangkat *edge*.
    5. **Aditya Reza Daffansyah**, **Anggota Tim 4**, *Hipster* (TI ITS): desain UI/UX dasbor dan casing, BMC, proposal, wawancara harga.
  - Panggilan di jadwal, matriks, dan sebutan singkat: Hikari, Bu Atin, Reza untuk Ahmad Syauqi Reza, Arya, dan Daffan untuk Aditya Reza Daffansyah. Nama lengkap tetap dipakai di tabel identitas.
- **Data pribadi** (NIM/NIP/NIK, nomor HP, email, isi portofolio, dan salinan PDF Google Docs lokal `Proposal_BROVER_Yg Udh dimasukkan ke docs.pdf`) **tidak disimpan di repositori publik**; diisi langsung pada salinan lokal di luar Git.
- **Filosofi Produk (`BROVER` = *Broiler* + *Rover*):** terinspirasi *NASA Planetary Rover*, kendaraan beroda pembawa instrumen yang masuk ke lingkungan kotor agar manusia tidak terlalu sering masuk. Sebutan utama: **`Rover Inspeksi`**.

---

## 2. Keputusan Teknis & Produk yang Sudah Dikunci (30 November 2026)

### A. Empat Fitur & Produk Tunggal (`BROVER`)
1. **F1 `Rover Inspeksi`:** disetir lewat web di Wi-Fi lokal (`192.168.4.1`), rem *Dead-Man's Switch* `500 ms` di `ESP32`, kecepatan `0,07–0,1 m/s`, sensor jarak memperlambat laju, bumper lunak. Kamera `IMX291` pada servo `DS3218` dua posisi: depan `~0–15°` (FPV, kelak CV navigasi) dan bawah `~45°` (foto feses saat berhenti di titik zona) dengan LED `5000K CRI >90`. Foto ponsel hanya sebagai **cadangan darurat** lewat Wi-Fi lokal rover bila lorong terhalang.
2. **F2 Mikroklimat:** `SHT31` + `DFRobot SEN0567` di rover, mencatat per menit 24 jam (posisi sensor tidak ditulis di dokumen); status Normal/Waspada/Bahaya terhadap tabel umur `Cobb 500`/`Ross 308` dan THI. Saat tidak berkeliling, rover parkir di dok dalam kandang dan mencatat udara per menit (**mode stasiun**). `SEN0567` dilaporkan sebagai indikator tren kualitatif dan dikalibrasi terhadap alat acuan saat pilot.
3. **F3 CV Feses (satu-satunya AI):** detektor berlisensi **Apache-2.0** (`YOLOX`/`RT-DETR`) yang dilatih dari data publik + foto rover lokal, diekspor ke **INT8 untuk NPU komputer *edge*** (plus ONNX untuk validasi silang). PoC di `Raspberry Pi 4` (NCNN/ONNX). Tidak ada layanan server ONNX terpisah karena `BROVER Saku` dihapus. Set uji lokal memuat foto kamera rover dan foto ponsel cadangan berpasangan; akurasi dilaporkan terpisah per sumber foto.
4. **F4 Dasbor `Next.js` PWA (tanpa skor 0–100):** standar umur, tren harian deplesi/pakan/air dari catatan ABK, ceklis gejala pernapasan dan catatan vaksin, triase 3 tombol (`Akan Saya Cek` / `Terlihat Normal` / `Laporkan ke Dokter Hewan`), laporan 1-klik WA/PDF, cuaca BMKG `adm4` dengan cadangan Open-Meteo.
- **Dihapus / dialihkan dari MVP:** paket `BROVER Saku` (aplikasi foto HP mandiri tanpa rover) & label paket `BROVER Kandang`, audio dan mikrofon (`INMP441`), Model #2 fisik ayam, deteksi bangkai, *node* sensor tetap, dan CO₂.
- **Operasi:** sensor mencatat 24 jam sejak ayam masuk; rover berkeliling **sesuai jadwal yang diatur peternak**, dengan bawaan dari tim **3 putaran foto feses per hari, pagi, siang, dan sore, setelah masa *brooding*** (notifikasi ke HP ABK, jam tidak ditulis di dokumen, nilai bawaan hanya ditulis di tabel concept Fitur 1); putaran ditunda bila suhu di dok melewati ambang cekaman panas; sesi dihentikan bila ayam tidak menyingkir, ada ayam terdorong jatuh atau terluka, atau suhu melewati ambang cekaman panas.
- ***Future work*:** CV navigasi, penjadwalan otomatis, **kamera termal** (menindaklanjuti saran Ibu Nirowati — Dispernakan KBB, setelah kajian isolasi bulu vs jendela termal kepala & *trade-off* biaya `MLX90640`/`FLIR Lepton`), aplikasi foto ponsel mandiri untuk peternak kecil & inferensi di HP, modul CO₂, riset mikrofon tetap, aplikasi mobile native, modul rel gantung.

### B. Arsitektur & Biaya
- ***Edge-cloud*, *offline* dulu:** `BROVER` berjalan penuh secara *offline* di Wi-Fi lokal + komputer *edge* INT8 + `SQLite WAL` tanpa internet, lalu menyinkronkan arsip lintas siklus, cuaca luar, dan laporan ke server pusat (`Golang` + `PostgreSQL`, VPS kelas 2 vCPU / 4 GB sekitar Rp139 ribu/bulan dibagi banyak peternak).
- **Perangkat final:** komputer *edge* ber-NPU dengan kriteria minimal NPU untuk INT8, RAM 4 GB, eMMC, Wi-Fi, dan dukungan ONNX. Di proposal, papan *edge* ditulis generik sebagai `Orange Pi` dan `Raspberry Pi` tanpa menyebut seri/spesifikasi papan, sedangkan di Concept 4.5 A, Bab 8.1–8.2, dan Panduan IoT tetap mencantumkan `Raspberry Pi 4` (PoC) dan `Orange Pi 3B` sebagai acuan harga BOM/HPP serta kandidat saat ini. Komponen lain: `ESP32`, *custom carrier PCB* + *conformal coating*, `LiFePO₄` 4S 12,8 V 6 Ah + charger 14,6 V di dok, `4× JGB37-520`, `2× BTS7960`, `A02YYUW`, `FS304-SHT31`, `SEN0567`, `IMX291` + `DS3218`.
- **BOM 18 item (tanpa `INMP441`):** subtotal Rp5.395.000–9.620.000; titik eceran **Rp7.230.000**, grosir **Rp5.864.000**. **HPP unit:** eceran **Rp8.180.000**, grosir **Rp6.714.000**. Pengadaan 100% e-commerce dan distributor lokal Indonesia.

### C. Model Bisnis Produk Tunggal (`Sewa per Siklus` & `Pembelian Unit`)
- **Produk Tunggal (`BROVER`), 2 Segmen & 2 Aliran Pendapatan Utama** *(menghapus `BROVER Saku`, label `BROVER Kandang`, dan layanan pascajual terpisah — selaras masukan Ibu Nirowati agar fokus ke peternakan menengah ke atas)*:
  - **2 Segmen Pelanggan:** (1) **Peternak Menengah–Besar** (`≥10.000 ekor` — Sewa per Siklus atau Pembelian Unit) dan (2) **Pembangun Kandang** (`PT Zara / KANOPIS` — Pembelian Unit).
  - **2 Aliran Pendapatan:**
    1. **Sewa per Siklus:** **Rp750.000/siklus per kandang**, kontrak **minimal 6 siklus** (`1 unit = 1 kandang`), dibayar setelah panen mengikuti RHPP (3–7 hari setelah panen), tidak menagih saat kandang kosong, perawatan berkala 1×/siklus dan penggantian komponen aus ditanggung tim. **Margin kontribusi operasional 81%–92%** (Rp609.600–Rp692.100/siklus) setelah biaya variabel **Rp53.400–Rp118.000/siklus** berbasis **UMK Kabupaten Bandung Barat 2026 (`Rp3.984.711/bulan` → `Rp23.033/jam`)**. Balik modal unit **11,8–13,4 siklus** (eceran) atau **9,7–11,0 siklus** (grosir), jauh sebelum umur ekonomis **4 tahun (30–39 siklus, PMK 72/2023)** berakhir.
    2. **Pembelian Unit:** **Rp11,5 juta/unit** (margin kotor **19%–39%**, garansi 1 tahun, opsi cicilan KUR 36 bulan Rp425–563 ribu/siklus lebih ringan dari sewa, harga volume untuk pembangun kandang); termasuk dok, pendampingan pasang & pelatihan ABK.
- **Titik Impas (BEP) & Simulasi Manfaat (Hipotesis Uji Lapangan, Tanpa *Overclaim*):** Nilai 1 ekor terselamatkan Rp22.100–36.400. Pada kandang 10.000 ekor, biaya sewa impas apabila **21–34 ekor** terselamatkan (**<0,4% populasi**), atau perbaikan FCR **0,004**. Pembelian Unit impas rata-rata **8–17 ekor/siklus** sepanjang 4 tahun. Tabel simulasi *what-if* ROI di Concept Bab 9.2 D (34 ekor = 0–65%; 50 ekor = 47–143%; FCR −0,01 = ~154%) diberi label tegas **hipotesis uji lapangan**, bukan klaim manfaat.
- **BMC 9 Blok Ringkas:** *Value Propositions*: `Monitoring Kondisi Kandang 24 Jam`, `Jalan Tanpa Internet`, `Feses Dicek Terjadwal`, `Bayar Setelah Panen`, `Lapor ke Dokter Hewan` (tanpa SDG). *Customer Relationships*: `Pendampingan Pasang`, `Notifikasi WhatsApp`, `Perawatan & Laporan Siklus`. *Channels*: `Dispernakan Kab. Bandung Barat`, `Pembangun Kandang`, `TSO & Poultry Shop` (tanpa Koperasi/B2B). *Key Resources*: generik berbasis peran (`Tim Multidisiplin TI, teknisi IoT & dokter hewan`, armada rover, model Apache-2.0 & data lokal, HKI). *Key Partners*: **murni mitra eksternal nyata** (`PT Zara Propertifarm Indonesia`, `PT Edura Cipta Gemilang`, `Dispernakan Kabupaten Bandung Barat`, `Peternakan Broiler Mitra`, `Pemasok Lokal`) — **tanpa Prodi Biologi UNJ**.
- **Biosekuriti Alat:** Satu unit sewa hanya melayani satu kandang selama kontrak minimal 6 siklus. **Sewa antarfarm jangka pendek dilarang keras.** Pemindahan unit pascakontrak mengikuti protokol delapan langkah pembersihan dan disinfeksi peralatan sesuai pedoman biosekuriti unggas Organisasi Kesehatan Hewan Dunia (WOAH Bab 6.5 — di proposal ditulis bahasa awam tanpa singkatan `WOAH Bab 6.5`).

### D. Status, Rencana, & Kebijakan Sitasi Proposal
- **Status 30 November 2026:** purwarupa awal sudah dirakit sebagian di lab (sasis 4WD beroda, motor, MOSFET, baterai & BMS, `ESP32`, `Raspberry Pi`, webcam, `HC-SR04`, serta **sensor suhu dan kelembapan**); kendali lewat web dan rem `500 ms` lulus uji; dasbor web versi awal berjalan; **sensor gas amonia (`SEN0567`) dan dok menyusul**; model CV belum dilatih. **TKT sistem utuh 3**; gerak & kendali web TKT 4; dasbor awal TKT 4; sensor udara TKT 4 *(suhu & kelembapan sudah dirakit, gas amonia & dok menyusul)*. Target **TKT 6** akhir *bootcamp* (Bulan 3) dan **TKT 7** akhir program (tahap hilirisasi).
- **Milestone (tanpa bulan kalender eksplisit, acuan durasi Pedoman hal. 4):** M0 tahap seleksi; M1 akhir Bulan 1 termasuk izin foto; M2 akhir Bulan 2 termasuk kesepakatan uji coba tertulis; M3 akhir Bulan 3 (akhir *bootcamp*); M4 tahap Demo Day dan Business Matching (LoI adopsi); M5 tahap hilirisasi 4 bulan (pilot 1–2 siklus dengan evaluasi efek terhadap deplesi dan FCR, draf HKI). Jadwal 12 minggu pola tangga (17 kegiatan) identik di Bab 9.7 concept, proposal 4.1, dan Gambar 08b — baris 15: **`Evaluasi ulang, optimasi akurasi, dan uji ketahanan model INT8 di komputer edge`** (`Arya`, Mg9–Mg11).
- **Rencana uji lapangan & wawancara primer:** wawancara awal dengan **Ibu Nirowati** (**Fungsional Medik Veteriner Ahli Muda, Dispernakan Kabupaten Bandung Barat**, izin pencantuman nama diberikan; fokus utama sapi/ruminansia dengan pemahaman gambaran umum unggas) dan komunikasi awal peternakan broiler milik keluarga anggota sudah dilakukan. Populasi broiler Kabupaten Bandung Barat: **11,04 juta ekor** (BPS Jabar 2024). Izin pengambilan foto Bulan 1, kesepakatan uji coba tertulis Bulan 2, LoI adopsi saat Business Matching.
- **Proyeksi adopsi 3 tahun (Bab 9.2 H concept):** 2027 dua unit pilot; 2028 8–11 unit bila LoI PT Zara terwujud; 2029 10–15 unit agar usaha impas dengan biaya tetap 1 teknisi UMK KBB + server (**Rp49,48 juta/tahun**).
- **Kebijakan Sitasi Proposal (30 Nov 2026):** Sitasi `[angka]` di proposal dibatasi ringkas menjadi **10 rujukan inti** yang hanya muncul pada **Bab 1 Executive Summary** (`[1]`–`[5]`) dan **Bab 2.4 Potensi Pasar & Bisnis** (`[1]`, `[6]`–`[10]`), dengan **0 tanda sitasi di seluruh tabel**. Seluruh referensi lengkap (~100 sumber) tetap tersimpan di Concept Bab 12.

---

## 3. *Hard Constraints* & Aturan Anti-*Overclaim* (WAJIB DIPATUHI)

1. **Hanya Jalur `D-FARM UNJ` (ayam broiler, *open* & *closed house*):** tolak topik pengolahan limbah/sampah (*waste-to-value*, kompos, biogas, maggot), abaikan `D-MARC`/PTML, dan **jangan** gunakan sensor tembak suhu tubuh (*thermogun/IR*).
2. **Pembedaan Veteriner (Organisasi Kesehatan Hewan Dunia / WOAH & masukan Ibu Nirowati):** `BROVER` adalah **alat inspeksi dan skrining gejala penyakit**, bukan alat biosekuriti dan bukan alat diagnosis otomatis; tidak pernah menampilkan resep atau dosis antibiotik.
3. **Anti-*Overclaim* Teknis & Ilmiah:**
   - *Preprint* (`arXiv`, `bioRxiv`, `medRxiv`, `SSRN`) tidak boleh menjadi bukti utama; gunakan jurnal *peer-reviewed* dan panduan resmi (`Cobb 500`, `Ross 308`, Kementan RI, WOAH).
   - Tidak ada skor kesehatan 0–100.
   - `DFRobot SEN0567` dilaporkan sebagai **indikator tren kualitatif NH₃**, bukan ppm sertifikasi lab.
   - Kata *lebih cepat* atau *dini* baru dipakai setelah selisih waktu antara peringatan sistem dan konfirmasi dokter hewan terukur saat pilot.
   - Simulasi manfaat / *what-if* ROI wajib dilabeli **hipotesis uji pilot**, bukan klaim manfaat saat ini.
   - Jadwal putaran diatur peternak; bawaannya dimulai setelah masa *brooding*, kecepatan awal `0,07–0,1 m/s`, dengan kriteria berhenti sesi.
4. **Pengadaan 100% dari e-commerce dan distributor lokal Indonesia.**
5. **Bahasa Bersih:** hindari kata `"wahana"`, `"UAV"`, `"patroli"`, `"LAN-First"`, `"derau lingkungan"`, serta nama tim/paket lama (`BROVER Saku`, `BROVER Kandang`, `Kota Cimahi`) pada dokumen aktif.
6. **Aturan Git, Privasi, & Riwayat (MUTLAK):**
   - **WAJIB mencatat setiap perubahan repository di [`HISTORY.md`](./HISTORY.md)** (dan memperbarui `MEMORY.md` jika konteks/keputusan berubah).
   - **DILARANG keras** meng-commit salinan Google Docs lokal yang berisi data pribadi (`Proposal_BROVER_Yg Udh dimasukkan ke docs.pdf`), `.gitignore`, PDF SmartEars Elsevier, atau berkas pribadi.
   - **WAJIB menggunakan standar *Conventional Commits*** (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, dll.) dan **DILARANG keras menyertakan trailer `Co-Authored-By` atau atribusi kontribusi AI/model/assistant mana pun**.

---

## 4. Peta Struktur Folder Repository

| Folder / File | Status | Isi & Fungsi |
| :--- | :---: | :--- |
| [`README.md`](./README.md) | **Aktif (GitHub Root)** | Salinan sinkron dari `PROJECT_CONCEPT_BROVER.md` dengan tautan relatif siap tampil di GitHub. **Jangan diedit manual**; jalankan `06_Project_Concept_BROVER/scripts/sync_readme.py`. |
| [`MEMORY.md`](./MEMORY.md) | **Aktif (Utama)** | Ringkasan konteks & keputusan terkunci (baca pertama kali). |
| [`HISTORY.md`](./HISTORY.md) | **Aktif (Wajib Log)** | Log kronologis seluruh perubahan repository. |
| [`.agent/rules/hackathon-context.md`](./.agent/rules/hackathon-context.md) | **Aktif (Rule)** | Aturan permanen AI agent untuk workspace ini. |
| [`00 Materi Sosialisasi/`](./00%20Materi%20Sosialisasi/) & PDF Pedoman di akar | **Arsip Resmi (Jangan Ubah)** | Dokumen asli panitia & mitra (PT ECG, PT Zara, Pedoman 2026). |
| `Template Proposal Peserta Kegiatan HackAthon 2026 -.docx` & `.docx.md` | **Arsip Resmi** | Template proposal panitia; versi markdown dipakai untuk membaca struktur. Pemetaan isinya ada di Bab 13 concept. |
| [`01_Context_Memory/`](./01_Context_Memory/) | **Aktif** | Profil Tim `Asprak`, aturan D-FARM & rubrik juri, profil PT Edura & PT Zara. |
| [`02_Problem_Research/`](./02_Problem_Research/) | **Referensi Riset** | Riset Top 5 masalah unggas Indonesia (`V3_TRANSPARAN.md` + `assets_v3/` + PDF). |
| [`03_Root_Cause_Analysis/`](./03_Root_Cause_Analysis/) | **Referensi Riset** | Bedah Ishikawa 6 dimensi, *5 Whys*, & *Vicious Cycle* penyakit + mikroklimat (+ PDF). |
| [`04_OpenSource_Solution_Discovery/`](./04_OpenSource_Solution_Discovery/) | **Referensi Riset** | Katalog terverifikasi proyek, GitHub, dataset, & model *open-source*. |
| [`05_Curated_Winners_And_Top_OpenSource/`](./05_Curated_Winners_And_Top_OpenSource/) | **Referensi Riset** | Audit kuantitatif & kurasi pemenang hackathon, repo, dan dataset terbaik. |
| [`06_Project_Concept_BROVER/`](./06_Project_Concept_BROVER/) | **Aktif (Utama)** | Concept lengkap **13 Bab** (`PROJECT_CONCEPT_BROVER.md`), gambar (`assets/`), skrip generator (`scripts/`), dan arsip gambar lama (`assets/history/`). |
| [`07_IoT_Hardware_Guide/`](./07_IoT_Hardware_Guide/) | **Aktif (Panduan 3 Tahap)** | Panduan Tahap 1 mobil kontrol web `192.168.4.1`, Tahap 2 purwarupa `Raspberry Pi 4` + servo kamera + dudukan sensor + dok, dan Tahap 3 final komputer *edge* ber-NPU dengan kandidat saat ini `Orange Pi 3B` + `LiFePO₄` + *carrier PCB*. |
| [`09_Proposal/`](./09_Proposal/) | **Aktif (Proposal)** | `PROPOSAL_BROVER_DRAFT.md`, `Proposal_BROVER_HackathonDeepTech2026.docx`, dan `.pdf` (13 halaman A4), dibangun dari `sumber/PROPOSAL_SOURCE.md` dengan `build_proposal.py` dan `build_docx.py`. 10 rujukan inti (0 di tabel), 0 titik koma, 0 tanda kurung di isi teks. Data pribadi tidak disimpan di sini. |
| [`08_Evaluasi_Proyek/`](./08_Evaluasi_Proyek/) | **Aktif (Evaluasi)** | `EVALUASI_OBJEKTIF_BROVER.md` (baseline, jangan diubah), `PETA_FITUR_DAN_BUKTI_BROVER.md`, `EVALUASI_ULANG_BROVER.md`, prompt sesi agent (`PROMPT_*.md`), dan `tools/`. **PDF SmartEars di folder ini berhak cipta Elsevier dan tidak boleh di-commit.** |

---

## 5. Status Progres & Langkah Berikutnya

- **Sudah Selesai:** riset masalah V3, RCA, kurasi *open-source*, wawancara awal Dispernakan Kabupaten Bandung Barat (Ibu Nirowati), penyederhanaan produk tunggal `BROVER` (Sewa RaaS + Pembelian Unit + Pascajual Opsional), *upgrade* BMC 9 blok, concept **13 Bab** tersinkron, 13 diagram aktif diperbarui, proposal 13 halaman A4 dengan 15 rujukan inti & 0 sitasi di tabel, serta purwarupa awal lab (4WD, `ESP32`, `Raspberry Pi`, webcam, `HC-SR04`, MOSFET, baterai/BMS, sensor suhu & kelembapan).
- **Tahap Berikutnya:**
  1. Sinkronkan salinan lokal Google Docs (teks baru, urutan anggota seragam, Sampul ITS + UNJ, 4 gambar revisi Daffan, tangkapan layar website di Lampiran, dan isi data pribadi di luar GitHub).
  2. Lengkapi rekam jejak anggota tim dan detail peternakan mitra pilot.
  3. Kerjakan jadwal 12 minggu Bab 9.7 (Bulan 1–3): lengkapi sensor gas amonia & dok, latih detektor Apache-2.0, kumpulkan data uji lokal, siapkan dasbor, dan tandatangani kesepakatan uji coba tertulis pada Bulan 2.
