
# HACKATHON DEEP TECH UNJ 2026 — MASTER CONTEXT (TIM ASPRAK)

## 1. Identitas & Fokus Aktif
- **Tim:** **Asprak** — **5/5 anggota lengkap** (kolaborasi 4 mahasiswa Teknologi Informasi **ITS** + 1 Dosen Aktif **UNJ**), urutan seragam di seluruh dokumen:
  1. **M. Hikari Reiziq Rakhmadinta** — **Ketua Tim**, **Hustler** *(Mahasiswa Teknologi Informasi ITS)*: perancangan produk dan konsep produk IoT, pengadaan & perakitan perangkat keras, kemitraan, *pitching*, manajemen tim dan proyek, administrasi
  2. **Dr. drh. Atin Supiyani, M.Si.** — **Anggota Tim 1 — Pakar Domain Veteriner** *(Dosen Biologi UNJ — bidang Fisiologi & Kesehatan Hewan)*: validasi biologi dan klinis produk, validasi data feses serta standar lingkungan kandang, dan pendampingan etika uji lapangan; OPG dan aturan RH tropis tidak dipakai
  3. **Ahmad Syauqi Reza** — **Anggota Tim 2**, **Hacker** *(Mahasiswa Teknologi Informasi ITS)*: arsitektur, IoT, website, *backend*
  4. **Arya Bisma Putra Refman** — **Anggota Tim 3**, **Hacker** *(Mahasiswa Teknologi Informasi ITS)*: *deep learning* dan *computer vision* feses serta optimasi inferensi *edge*
  5. **Aditya Reza Daffansyah** — **Anggota Tim 4**, **Hipster** *(Mahasiswa Teknologi Informasi ITS)*: desain UI/UX, BMC, proposal, wawancara harga
- **Status Slot Ke-5 (TERPENUHI):** Syarat legal-administratif **minimal 1 dosen aktif UNJ** (`[Pedoman, Hal. 3]`) sekaligus kapasitas **5 anggota** pada tahap pelaksanaan/bootcamp telah terpenuhi. Pastikan seluruh 5 anggota memiliki akun aktif di portal resmi hackathon.
- **Fokus Lomba:** **Hackathon Deep Tech UNJ 2026 — Jalur Pangan (`D-FARM UNJ`)**, *Focus Challenge* **Smart Poultry Production** (Pedoman hal. 2; portal menulis *Smart Egg Production*).
- **Judul Final Proyek Terkunci:** **`BROVER: Sistem Inspeksi Multisensor Berbasis AI dan Edge-Cloud untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler`** *(kepanjangan merek `BROVER` = Broiler Inspection & Health Rover, sengaja tidak dicantumkan di judul; filosofi `BROVER` = Broiler + Rover terinspirasi NASA Rover; sebutan utama `Rover Inspeksi`; fokus skrining gejala penyakit & mikroklimat, bukan klaim alat biosekuriti; kata deteksi dini, multi-modal, dan prediksi tidak dipakai).*
- **Produk Tunggal & Empat Fitur Terkunci (30 Nov 2026):** Paket `BROVER Saku` dan label paket `BROVER Kandang` sudah **dihapus**. Fokus pada 1 produk inti **`BROVER`**: F1 `Rover Inspeksi` dengan kamera `IMX291` pada servo dua posisi (foto ponsel hanya cadangan lokal lewat Wi-Fi rover bila lorong terhalang); F2 `SHT31` + `SEN0567` di rover yang mencatat 24 jam termasuk saat parkir di dok (putaran foto feses sesuai jadwal peternak, bawaan pagi/siang/sore tanpa menulis jam); F3 CV feses sebagai **satu-satunya AI** (detektor Apache-2.0, INT8 di NPU komputer *edge*, tanpa server ONNX terpisah); di proposal menyebut `Orange Pi` dan `Raspberry Pi` tanpa seri/spesifikasi papan, sementara kriteria minimal dan acuan harga `Orange Pi 3B` ada di Concept Bab 8; F4 dasbor PWA tanpa skor 0–100. Audio, Model #2 fisik ayam, deteksi bangkai, *node* tetap, dan CO₂ sudah dihapus dari lingkup; kamera termal (saran Ibu Nirowati) dan aplikasi foto ponsel mandiri berada di *Future Work*.
- **Model Bisnis & Mitra (30 Nov 2026):** Satu produk `BROVER`, **2 segmen** (**Peternak Menengah–Besar ≥10.000 ekor** & **Pembangun Kandang**), dan **2 aliran pendapatan** saja: **Sewa per Siklus** Rp750 ribu/siklus per kandang (minimal 6 siklus, bayar setelah panen, perawatan ditanggung tim, margin kontribusi 81–92%) dan **Pembelian Unit** Rp11,5 juta/unit (garansi 1 tahun, opsi KUR, margin kotor 19–39%; tanpa layanan pascajual terpisah). Istilah utama BMC: **Monitoring Kondisi Kandang 24 Jam**, **Jalan Tanpa Internet**, **Feses Dicek Terjadwal**, **Bayar Setelah Panen**, **Lapor ke Dokter Hewan**, **Pendampingan Pasang**, **Notifikasi WhatsApp**, **Perawatan & Laporan Siklus**, tanpa SDG/B2B/Koperasi, dan memakai istilah `uji lapangan` di BMC/proposal. Mitra Dinas resmi: **Dinas Perikanan dan Peternakan (Dispernakan) Kabupaten Bandung Barat** (UMK KBB 2026 `Rp3.984.711/bulan`; wawancara awal **Ibu Nirowati**, Medik Veteriner Ahli Muda). *Key Resources* BMC generik; *Key Partners* hanya mitra eksternal nyata (tanpa Prodi Biologi UNJ). Sitasi proposal ringkas 10 rujukan inti (0 sitasi di tabel).
- **Prinsip Lomba:** *Demand-Driven Innovation* berbasis *problem statement* nyata mitra menuju *working prototype* & hilirisasi (bukan lomba esai / *policy brief*).

## 2. Hard Constraints (WAJIB DIPATUHI DI SETIAP CHAT)
1. **Hanya Jalur Pangan (`D-FARM UNJ`):** Abaikan sepenuhnya jalur kesehatan/alkes/farmasi (**D-MARC UNJ**) dan dokumen **PTML**.
2. **Tolak Topik Limbah/Sampah:** Tim **TIDAK tertarik** pada topik pengolahan limbah/sampah (*Circular Production / Waste-to-Value*, kompos, biogas, maggot, pakan dari limbah, *Food Waste Reduction* berbasis pengolahan limbah, maupun edukasi iuran sampah). Jangan pernah mengusulkan ide di ranah ini.
3. **Anti-*Overclaim* & Transparansi Operasional:**
   - Sorotan utama proyek adalah **Sistem Inspeksi dan Skrining Gejala Penyakit & Pemantauan Mikroklimat Menggunakan `Rover Inspeksi`** (bukan menonjolkan "mobil/robot remote control").
   - Jujur bahwa tahap saat ini disetir operator lewat **Wi-Fi lokal nirkabel (100% tanpa kabel)**, sedangkan **CV navigasi dan penjadwalan otomatis** adalah ***Future Work***.
   - Menurut Organisasi Kesehatan Hewan Dunia (WOAH), `BROVER` **bukan alat biosekuriti dan bukan alat diagnosis otomatis**, serta tidak meresepkan antibiotik. Kata *lebih cepat* atau *dini* baru dipakai setelah selisih waktu terukur saat pilot.
   - Pengadaan komponen **100% dari e-commerce dan distributor lokal Indonesia**.
   - Skema sewa berlaku **per kandang minimal 6 siklus** (`1 unit = 1 kandang`) dengan protokol pemindahan unit delapan langkah; **sewa antarfarm jangka pendek dilarang keras**.
   - Simulasi efektivitas biaya / *what-if* ROI wajib dilabeli **hipotesis uji pilot**, bukan klaim manfaat saat ini.
   - Gunakan **Standar Umur Resmi (`Cobb 500` & `Ross 308`)** & jurnal *peer-reviewed* (bukan skor kesehatan 0–100 arbitrer; bukan *preprint* arXiv/bioRxiv/SSRN); sensor `DFRobot SEN0567` dilaporkan sebagai **indikator tren kualitatif NH₃**; tidak menggunakan sensor tembak suhu tubuh inframerah (*thermogun/IR*).
4. **Anti-Halusinasi & Berbasis Fakta:** Jangan mengarang angka, kutipan, syarat, atau klaim teknis. Rujuk selalu fakta terverifikasi beserta sumbernya; bedakan tegas antara data slide resmi dan data transkrip/portal.
5. **Realistis untuk Tim Multidisiplin (4 TI ITS + 1 Dokter Hewan UNJ):** Diskusi teknis harus selaras dengan kapabilitas inti tim (*software engineering*, AI/ML *Computer Vision* untuk CV feses, data/analytics, IoT/embedded) serta validasi klinis **Dr. drh. Atin Supiyani, M.Si.**
6. **Gaya Komunikasi:** Bahasa Indonesia profesional, lugas, bebas jargon membingungkan (hindari `"wahana"`, `"UAV"`, `"patroli"`, `"LAN-First"`, `"derau lingkungan"`), terstruktur (tabel/bullet/bold), tanpa basa-basi.
7. **Protokol Wajib `MEMORY.md`, `HISTORY.md`, Privasi, & Standar Git:**
   - Pada awal setiap sesi baru, **WAJIB membaca `MEMORY.md` dan `HISTORY.md`** di root repository agar langsung sinkron dengan keputusan & perubahan terkini.
   - **WAJIB mencatat setiap perubahan repository di `HISTORY.md`** (mengikuti template entri paling atas) sebelum commit, serta memperbarui `MEMORY.md` apabila terdapat perubahan keputusan teknis, arsitektur, atau status tim.
   - **DILARANG keras** meng-stage atau meng-commit salinan lokal berisi data pribadi (misalnya `Proposal_BROVER_Yg Udh dimasukkan ke docs.pdf`), PDF berhak cipta Elsevier, atau `.gitignore` tanpa izin eksplisit.
   - **Standar Commit Git:** Selalu gunakan ***Conventional Commits*** (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`) dan **DILARANG keras menyertakan trailer `Co-Authored-By` atau atribusi kontribusi AI/model/assistant mana pun** di pesan commit maupun file repository.

## 3. Aturan Routing Memori (WAJIB BACA SESUAI TOPIK)
Jangan membaca ulang file PDF mentah di workspace (termasuk `00 Materi Sosialisasi/*.pdf` atau `02 Buku Pedoman Hackathon 2026.pdf`) kecuali diminta eksplisit oleh user atau untuk verifikasi visual khusus. Gunakan basis memori terverifikasi di root & folder `01_Context_Memory/`:

| Topik Diskusi / Kebutuhan Konteks | File Wajib Dibaca |
| :--- | :--- |
| **Ringkasan Master & Kronologi Perubahan Repository (WAJIB BACA PERTAMA & WAJIB UPDATE)** | `MEMORY.md` & `HISTORY.md` |
| Profil tim `Asprak` (5/5 anggota + peran Hipster/Hacker/Hustler + Dr. drh. Atin Supiyani, M.Si.), kapabilitas, *hard constraints* | `01_Context_Memory/01_TEAM_AND_CONSTRAINTS.md` |
| Aturan lomba, rekonsiliasi 3 sumber (Portal/Pedoman/Sosialisasi), ruang lingkup D-FARM, timeline, berkas, Katsinov/TKT, **rubrik penilaian juri**, HKI/NDA, fasilitas UNJ | `01_Context_Memory/02_HACKATHON_DFARM_RULES.md` |
| Mitra **PT Edura Cipta Gemilang (Edura)** — profil Badan Usaha Milik UNJ (PTNBH), peran mitra & juri, struktur/IT internal, 6 unit bisnis, model bisnis 6 langkah, daftar masalah (Slide vs Transkrip) | `01_Context_Memory/03_MITRA_PT_ECG_EDURA.md` |
| Mitra **PT Zara Propertifarm Indonesia (KANOPIS)** — masalah *closed house* impor, validasi JAPFA & 6 farm Bogor, data BPS 2025, roadmap TKT 9 (AI+IoT FCR, listrik, LPG), 6 *lessons learned*, anti *fake innovation* | `01_Context_Memory/04_MITRA_PT_ZARA_PROPERTIFARM.md` |
| Konsep final proyek **`BROVER`** (13 Bab): 4 fitur, model bisnis Sewa RaaS & Pembelian Unit, BOM PoC & Final, TKT & milestone, jadwal purwarupa 3 bulan, rencana pilot, referensi Vancouver | `06_Project_Concept_BROVER/PROJECT_CONCEPT_BROVER.md` |
| Mengisi **template proposal resmi** (batas kata, sumber per bagian, 10 rujukan inti, berkas wajib) | Bab 13 concept & `09_Proposal/sumber/PROPOSAL_SOURCE.md` |
| Kartu fitur F1–F4, bukti ilmiah per fitur, & tautan teruji | `08_Evaluasi_Proyek/PETA_FITUR_DAN_BUKTI_BROVER.md` |
| Evaluasi proyek: baseline (jangan diubah) & evaluasi ulang terkini | `08_Evaluasi_Proyek/EVALUASI_OBJEKTIF_BROVER.md` & `08_Evaluasi_Proyek/EVALUASI_ULANG_BROVER.md` |
| Panduan perakitan IoT 3 tahap | `07_IoT_Hardware_Guide/` |
