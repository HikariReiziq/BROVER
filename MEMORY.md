# MEMORY: Single Source of Truth Proyek `BROVER` (Tim `Asprak`)

> **WAJIB DIBACA PERTAMA KALI** oleh setiap anggota tim maupun AI agent pada sesi baru sebelum membaca file lain atau melakukan perubahan di repository ini.  
> **ATURAN WAJIB:** Setiap perubahan pada repository **WAJIB** dicatat di [`HISTORY.md`](./HISTORY.md), dan apabila ada keputusan teknis/produk/tim yang berubah, **WAJIB** diperbarui juga pada file `MEMORY.md` ini.  
> **Pembaruan terakhir:** 29 November 2026, penyelarasan peran Dr. drh. Atin Supiyani, M.Si. (*validasi biologi dan klinis produk, validasi data feses serta standar lingkungan kandang, dan pendampingan etika uji lapangan*) di seluruh dokumen dan portal, penyebutan *seperangkat sensor* di proposal, jadwal Bulan 1–3 tanpa bulan kalender eksplisit, serta pembangunan ulang docx dan PDF 14 halaman. Rincian perubahan dan sisa risiko ada di [`EVALUASI_ULANG_BROVER.md`](./08_Evaluasi_Proyek/EVALUASI_ULANG_BROVER.md).

---

## 1. Identitas Proyek & Tim Terkunci

- **Kompetisi:** Hackathon Deep Tech UNJ 2026, Jalur Pangan **`D-FARM UNJ`**, *Focus Challenge* **Smart Poultry Production** (Pedoman hal. 2; portal menulis *Smart Egg Production*).
- **Judul Final Proyek:**
  > **`BROVER: Sistem Inspeksi Multisensor Berbasis AI dan Edge-Cloud untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler`**
  > Kepanjangan merek `BROVER` = *Broiler Inspection & Health Rover*, hanya ditulis di bagian filosofi. Kata kunci produk adalah **skrining**; kata *deteksi dini*, *multi-modal*, dan *prediksi* tidak dipakai.
- **Nama Tim:** **Asprak** (`5/5` anggota: 4 mahasiswa Teknologi Informasi **ITS** + 1 dosen aktif Biologi **UNJ**; syarat minimal 1 dosen aktif UNJ **TERPENUHI**). Institusi di sampul proposal: **ITS dan UNJ**.
  1. **M. Hikari Reiziq Rakhmadinta**, **Ketua Tim**, *Hustler* (TI ITS): perancangan produk dan konsep produk IoT, kemitraan, *pitching*, manajemen tim dan proyek, administrasi.
  2. **Ahmad Syauqi Reza**, *Hacker* (TI ITS): arsitektur sistem, IoT dan firmware `ESP32`, website `Next.js` PWA, *backend* `Golang`.
  3. **Arya Bisma Putra Refman**, *Hacker* (TI ITS): *deep learning* dan *computer vision* feses: data, pelatihan, kuantisasi, evaluasi per sumber foto, inferensi BROVER Saku.
  4. **Aditya Reza Daffansyah**, *Hipster* (TI ITS): desain UI/UX dasbor dan casing, BMC, proposal.
  5. **Dr. drh. Atin Supiyani, M.Si.**, Pakar Domain Veteriner (Dosen Biologi UNJ, Fisiologi & Kesehatan Hewan): validasi biologi dan klinis produk, validasi data feses serta standar lingkungan kandang, dan pendampingan etika uji lapangan. OPG dan aturan RH tropis tidak dipakai (keputusan 29 Nov 2026); RH di atas 70 persen dinilai lewat THI.
  - Panggilan di jadwal, matriks, dan sebutan singkat: Hikari, Reza untuk Ahmad Syauqi Reza, Arya, Daffan untuk Aditya Reza Daffansyah, dan Bu Atin. Nama lengkap tetap dipakai di tabel identitas.
- **Data pribadi** (NIM/NIP/NIK, nomor HP, email, isi portofolio) **tidak disimpan di repositori**; diisi langsung di berkas docx proposal.
- **Filosofi Produk (`BROVER` = *Broiler* + *Rover*):** terinspirasi *NASA Planetary Rover*, kendaraan beroda pembawa instrumen yang masuk ke lingkungan kotor agar manusia tidak terlalu sering masuk. Sebutan utama: **`Rover Inspeksi`**.

---

## 2. Keputusan Teknis & Produk yang Sudah Dikunci (28 November 2026)

### A. Empat Fitur
1. **F1 `Rover Inspeksi`:** disetir lewat web di Wi-Fi lokal (`192.168.4.1`), rem *Dead-Man's Switch* `500 ms` di `ESP32`, kecepatan `0,07–0,1 m/s`, sensor jarak memperlambat laju, bumper lunak. Kamera `IMX291` pada servo `DS3218` dua posisi: depan `~0–15°` (FPV, kelak CV navigasi) dan bawah `~45°` (foto feses saat berhenti di titik zona) dengan LED `5000K CRI >90`. Foto HP menjadi cadangan BROVER Kandang dan sumber utama BROVER Saku.
2. **F2 Mikroklimat:** `SHT31` + `DFRobot SEN0567` di rover, mencatat per menit 24 jam (posisi sensor tidak ditulis di dokumen); status Normal/Waspada/Bahaya terhadap tabel umur `Cobb 500`/`Ross 308` dan THI. Saat tidak berkeliling, rover parkir di dok dalam kandang dan mencatat udara per menit (**mode stasiun**). `SEN0567` dilaporkan sebagai indikator tren kualitatif dan dikalibrasi terhadap alat acuan saat pilot.
3. **F3 CV Feses (satu-satunya AI):** detektor berlisensi **Apache-2.0** (`YOLOX`/`RT-DETR`) dengan *pipeline* yang sama untuk foto rover dan foto HP, dilatih dari data publik + foto rover. Diekspor ke **INT8 untuk NPU komputer *edge*** dan **ONNX FP32** (server, ONNX Runtime CPU untuk BROVER Saku). PoC di `Raspberry Pi 4` (NCNN/ONNX). Set uji lokal memuat foto rover dan HP berpasangan; akurasi dilaporkan terpisah per sumber foto; BROVER Saku baru dirilis setelah akurasi foto HP diukur. Inferensi langsung di HP adalah *future work*.
4. **F4 Dasbor `Next.js` PWA (tanpa skor 0–100):** standar umur, tren harian deplesi/pakan/air dari catatan ABK, ceklis gejala pernapasan dan catatan vaksin, triase 3 tombol (`Akan Saya Cek` / `Terlihat Normal` / `Laporkan ke Dokter Hewan`), laporan 1-klik WA/PDF, cuaca BMKG `adm4` dengan cadangan Open-Meteo.
- **Dihapus dari lingkup:** audio dan mikrofon (`INMP441`), Model #2 fisik ayam, deteksi bangkai, *node* sensor tetap, dan CO₂.
- **Operasi:** sensor mencatat 24 jam sejak ayam masuk; rover berkeliling **sesuai jadwal yang diatur peternak**, dengan bawaan dari tim **3 putaran foto feses per hari, pagi, siang, dan sore, setelah masa *brooding*** (notifikasi ke HP ABK, jam tidak ditulis di dokumen, nilai bawaan hanya ditulis di tabel concept Fitur 1); putaran ditunda bila suhu di dok melewati ambang cekaman panas; sesi dihentikan bila ayam tidak menyingkir, ada ayam terdorong jatuh atau terluka, atau suhu melewati ambang cekaman panas.
- ***Future work*:** CV navigasi, penjadwalan otomatis, inferensi di HP, modul CO₂, kamera termal, riset mikrofon tetap, aplikasi mobile native, modul rel gantung.

### B. Arsitektur & Biaya
- ***Edge-cloud*, *offline* dulu:** BROVER Kandang berjalan di Wi-Fi lokal + `SQLite WAL` tanpa internet. BROVER Saku mengantre foto di PWA saat tidak ada sinyal, lalu diproses di server pusat (`Golang` + `PostgreSQL` + ONNX Runtime; VPS kelas 2 vCPU / 4 GB sekitar Rp139 ribu/bulan dibagi banyak peternak). Jalur server Saku dibangun setelah inferensi rover berjalan.
- **Perangkat final:** komputer *edge* ber-NPU dengan kriteria minimal NPU untuk INT8, RAM 4 GB, eMMC, Wi-Fi, dan dukungan ONNX. Di proposal, papan *edge* ditulis generik sebagai `Orange Pi` dan `Raspberry Pi` tanpa menyebut seri/spesifikasi papan (agar tidak terikat pada satu seri), sedangkan di Concept 4.5 A, Bab 8.1–8.2, dan Panduan IoT tetap mencantumkan `Raspberry Pi 4` (PoC) dan `Orange Pi 3B` sebagai acuan harga BOM/HPP serta kandidat saat ini. Komponen lain: `ESP32`, *custom carrier PCB* + *conformal coating*, `LiFePO₄` 4S 12,8 V 6 Ah + charger 14,6 V di dok, `4× JGB37-520`, `2× BTS7960`, `A02YYUW`, `FS304-SHT31`, `SEN0567`, `IMX291` + `DS3218`.
- **BOM 18 item (tanpa `INMP441`):** subtotal Rp5.395.000–9.620.000; titik eceran **Rp7.230.000**, grosir **Rp5.864.000**. **HPP unit:** eceran **Rp8.180.000**, grosir **Rp6.714.000**. Pengadaan 100% e-commerce dan distributor lokal Indonesia.

### C. Paket & Bisnis (Titik Impas, Tanpa ROI)
- **BROVER Saku:** Rp75.000/siklus; foto HP, tanpa perangkat, tanpa kontrak minimum. Titik impas peternak setara **2,1–3,4 ekor** ayam terselamatkan per siklus.
- **BROVER Kandang (langganan):** Rp750.000/siklus per kandang; kontrak minimal 6 siklus; perawatan oleh tim. Titik impas **21–34 ekor** per siklus, atau perbaikan FCR sekitar **0,004** pada kandang 10.000 ekor. Balik modal unit bagi tim **11,8–13,5 siklus** (eceran) atau **9,7–11,1 siklus** (grosir), dengan biaya kunjungan berbasis UMK Kota Cimahi dan umur ekonomis 4 tahun (PMK 72/2023).
- **Pembelian Unit BROVER Kandang:** **Rp11,5 juta/unit**, dikonfirmasi tim 29 November 2026; termasuk *cloud* 6 siklus pertama lalu iuran opsional Rp75.000/siklus. Dasarnya: batas bawah biaya Rp8,5–9,4 juta, total langganan sepanjang umur alat Rp22,5–29,3 juta, dan cicilan KUR 36 bulan Rp425–563 ribu per siklus (Bab 9.2 E concept).
- Semua paket ditagih per siklus setelah panen (RHPP terbit 3–7 hari setelah panen). Nilai 1 ekor terselamatkan Rp22.100–36.400. Setiap asumsi punya dasar objektif di Tabel Dasar Asumsi (Bab 9.2 C concept); lama kunjungan perawatan 2–4 jam belum ada datanya dan diukur saat pilot. Titik impas adalah **hipotesis pilot**, bukan klaim manfaat. Proyeksi ROI 5 tahun lama sudah dihapus.
- **Langganan berlaku per kandang.** Unit hanya dipindah setelah kontrak selesai, mengikuti protokol pemindahan unit (Bab 9.2 G concept, berbasis WOAH Bab 6.5). **Sewa antarfarm jangka pendek dilarang.**

### D. Status & Rencana
- **Status 28 November 2026:** rover Tahap 1 sudah dirakit dan lulus uji jalan lewat web serta rem 500 ms; dasbor web versi awal berjalan; model CV belum dilatih. **TKT sistem utuh 3**; gerak dan kendali web TKT 4; dasbor TKT 4. Target **TKT 6** akhir *bootcamp* (Bulan 3) dan **TKT 7** akhir program (akhir tahap hilirisasi).
- **Milestone (tanpa bulan kalender eksplisit, acuan durasi Pedoman hal. 4):** M0 tahap seleksi; M1 akhir Bulan 1 termasuk izin foto; M2 akhir Bulan 2 termasuk kesepakatan uji coba tertulis; M3 akhir Bulan 3 (akhir *bootcamp*); M4 tahap Demo Day dan Business Matching (LoI adopsi); M5 tahap hilirisasi 4 bulan (pilot 1–2 siklus dengan evaluasi efek terhadap deplesi dan FCR, draf HKI). Jadwal 12 minggu pola tangga ada di Bab 9.7 concept, proposal 4.1, dan Gambar 08b, dengan paling banyak 2 kegiatan bersamaan per orang, tanpa baris pendampingan atau manajemen proyek, dan baris 14 memakai frasa kalibrasi sensor amonia.
- **Rencana uji lapangan:** komunikasi awal dengan Dinas Pangan dan Pertanian Kota Cimahi dan peternakan broiler milik keluarga salah satu anggota tim sudah dilakukan (hubungan keluarga diungkap terbuka; tipe kandang dan skala menunggu konfirmasi). Izin pengambilan foto Bulan 1, kesepakatan uji coba tertulis Bulan 2, LoI adopsi saat Business Matching.
- **Proyeksi adopsi 3 tahun (Bab 9.2 H concept):** 2027 dua unit pilot; 2028 8–11 unit bila LoI PT Zara terwujud; 2029 10–15 unit, yaitu jumlah minimal agar tim impas.

---

## 3. *Hard Constraints* & Aturan Anti-*Overclaim* (WAJIB DIPATUHI)

1. **Hanya Jalur `D-FARM UNJ` (ayam broiler, *open* & *closed house*):** tolak topik pengolahan limbah/sampah (*waste-to-value*, kompos, biogas, maggot), abaikan `D-MARC`/PTML, dan **jangan** gunakan sensor tembak suhu tubuh (*thermogun/IR*).
2. **Pembedaan Veteriner (WOAH & masukan Medik Veteriner Dinas Peternakan):** `BROVER` adalah **alat inspeksi dan skrining gejala penyakit**, bukan alat biosekuriti dan bukan alat diagnosis otomatis; tidak pernah menampilkan resep atau dosis antibiotik.
3. **Anti-*Overclaim* Teknis & Ilmiah:**
   - *Preprint* (`arXiv`, `bioRxiv`, `medRxiv`, `SSRN`) tidak boleh menjadi bukti utama; gunakan jurnal *peer-reviewed* dan panduan resmi (`Cobb 500`, `Ross 308`, Kementan RI, WOAH).
   - Tidak ada skor kesehatan 0–100.
   - `DFRobot SEN0567` dilaporkan sebagai **indikator tren kualitatif NH₃**, bukan ppm sertifikasi lab.
   - Kata *lebih cepat* atau *dini* baru dipakai setelah selisih waktu antara peringatan sistem dan konfirmasi dokter hewan terukur saat pilot.
   - Jadwal putaran diatur peternak; bawaannya dimulai setelah masa *brooding*, kecepatan awal `0,07–0,1 m/s`, dengan kriteria berhenti sesi.
4. **Pengadaan 100% dari e-commerce dan distributor lokal Indonesia.**
5. **Bahasa Bersih:** hindari kata `"wahana"`, `"UAV"`, `"patroli"`, `"LAN-First"`, `"derau lingkungan"`, serta nama tim lama pada dokumen aktif.
6. **Aturan Git & Riwayat (MUTLAK):**
   - **WAJIB mencatat setiap perubahan repository di [`HISTORY.md`](./HISTORY.md)** (dan memperbarui `MEMORY.md` jika konteks/keputusan berubah).
   - **WAJIB menggunakan standar *Conventional Commits*** (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, dll.).
   - **DILARANG keras menyertakan trailer `Co-Authored-By` atau atribusi kontribusi AI/model/assistant mana pun** di dalam pesan commit, dokumentasi, maupun kode.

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
| [`06_Project_Concept_BROVER/`](./06_Project_Concept_BROVER/) | **Aktif (Utama)** | Concept lengkap **13 Bab** (`PROJECT_CONCEPT_BROVER.md`, termasuk Bab 13 pemetaan ke template proposal), gambar (`assets/`), skrip generator (`scripts/`), dan arsip gambar lama (`assets/history/`). |
| [`07_IoT_Hardware_Guide/`](./07_IoT_Hardware_Guide/) | **Aktif (Panduan 3 Tahap)** | Panduan Tahap 1 mobil kontrol web `192.168.4.1`, Tahap 2 purwarupa `Raspberry Pi 4` + servo kamera + dudukan sensor + dok, dan Tahap 3 final komputer *edge* ber-NPU dengan kandidat saat ini `Orange Pi 3B` + `LiFePO₄` + *carrier PCB*. Foto komponen yang tidak dipakai lagi diarsipkan di `assets/history/`. |
| [`09_Proposal/`](./09_Proposal/) | **Aktif (Proposal)** | `PROPOSAL_BROVER_DRAFT.md`, `Proposal_BROVER_HackathonDeepTech2026.docx`, dan `.pdf` (14 halaman), dibangun dari `sumber/PROPOSAL_SOURCE.md` dengan `build_proposal.py` dan `build_docx.py`. Jadwal memakai Bulan 1–3 tanpa bulan kalender eksplisit; sensor ditulis dengan bahasa awam (sensor suhu, kelembapan, dan sensor amonia, tanpa kode `SHT31`/`SEN0567`). Data pribadi tidak disimpan di sini. |
| [`08_Evaluasi_Proyek/`](./08_Evaluasi_Proyek/) | **Aktif (Evaluasi)** | `EVALUASI_OBJEKTIF_BROVER.md` (baseline, jangan diubah), `PETA_FITUR_DAN_BUKTI_BROVER.md` (kartu fitur & bukti), `EVALUASI_ULANG_BROVER.md` (evaluasi setelah sinkronisasi 28 Nov 2026), prompt sesi agent (`PROMPT_*.md`), dan `tools/` (cek tautan, cek gaya, ekspor PDF). **PDF SmartEars di folder ini berhak cipta Elsevier dan tidak boleh di-commit**, jadi jangan `git add` seluruh folder. |

---

## 5. Status Progres & Langkah Berikutnya

- **Sudah Selesai:** riset masalah V3, RCA, kurasi *open-source*, judul final, tim 5/5, concept **13 Bab** yang sudah mencakup semua bagian template proposal (rumusan masalah, calon pengguna, komponen *deeptech*, status TKT, jadwal purwarupa 3 bulan, rencana pilot & hilirisasi, target luaran, 96 rujukan Vancouver), 13 gambar aktif termasuk `08b` jadwal 3 bulan dan `09` titik impas, panduan IoT 3 tahap, peta fitur & bukti, serta evaluasi ulang.
- **Tahap Berikutnya:**
  1. **Isi data pribadi** (NIM/NIP/NIK, HP, email, tanda tangan, portofolio) pada salinan lokal `09_Proposal/Proposal_BROVER_HackathonDeepTech2026.docx` di luar repositori publik.
  2. Kirim rekam jejak anggota tim dan detail peternakan mitra pilot.
  3. Kerjakan jadwal 12 minggu Bab 9.7 (Bulan 1–3): Rover Tahap 2, detektor Apache-2.0, data uji lokal berpasangan, dasbor, dan kesepakatan uji coba tertulis pada Bulan 2.
  4. Untuk sesi agent berikutnya, pakai prompt [`PROMPT_ANTIGRAVITY_LANJUTAN_PROYEK_BROVER.md`](./08_Evaluasi_Proyek/PROMPT_ANTIGRAVITY_LANJUTAN_PROYEK_BROVER.md) dari branch `main`.
