# Panduan Wawancara Lapangan: Medik Veteriner Ahli Muda (Dinas Peternakan)

> **Konteks Proyek:** `BROVER: Sistem Inspeksi Multisensor Berbasis AI dan Edge-Cloud untuk Skrining Gejala Penyakit serta Pemantauan Mikroklimat Kandang Ayam Broiler` (Tim **Asprak** — Hackathon Deep Tech UNJ 2026, Jalur `D-FARM UNJ`).  
> **Status Dokumen:** Panduan wawancara siap pakai (**belum berisi hasil wawancara**). Hasil wawancara nyata dicatat di Bagian 5 setelah sesi selesai agar seluruh kutipan di Concept dan Proposal tetap berbasis fakta lapangan.

---

## 1. Profil Narasumber, Tujuan, & Aturan Main Wawancara

- **Narasumber:** Pejabat Fungsional **Medik Veteriner Ahli Muda** di Dinas yang membidangi urusan peternakan dan kesehatan hewan (misalnya Seksi Peternakan / UPTD Puskeswan).
- **Karakteristik Kunci:** Fokus kerja utama narasumber berada pada komoditas **sapi (ruminansia)** dan hanya mengetahui gambaran dasar mengenai unggas. Oleh karena itu, **wawancara tidak boleh menguji teknis ayam broiler** (seperti kurva `Cobb 500`, dosis vaksin, atau patologi klinis unggas).
- **Nilai Strategis Narasumber bagi BROVER:** Pengalaman nyata beliau sebagai dokter hewan Dinas justru sangat kuat pada 5 hal **lintas komoditas** yang dibutuhkan langsung oleh [PROJECT_CONCEPT_BROVER.md](../06_Project_Concept_BROVER/PROJECT_CONCEPT_BROVER.md) dan [PROPOSAL_BROVER_DRAFT.md](../09_Proposal/PROPOSAL_BROVER_DRAFT.md):
  1. Alur nyata pengaduan dan pelaporan penyakit ternak oleh peternak rakyat ke Dinas/Puskeswan.
  2. Bukti awal apa yang benar-benar dibutuhkan dokter hewan saat triase jarak jauh lewat WhatsApp/telepon.
  3. Perilaku pengobatan/antibiotik mandiri tanpa dokter hewan dan batas etika alat skrining digital.
  4. Psikologi peternak rakyat soal privasi data kandang, biosekuriti keluar-masuk kandang, dan hambatan adopsi teknologi/kebiasaan baru.
  5. Alur izin/kolaborasi resmi uji coba lapangan bersama Dinas serta rujukan ke rekan sejawat bidang unggas.
- **Estimasi Durasi:**
  - **Mode Ringkas (20–30 menit):** Gunakan **Pertanyaan Utama** Q1–Q10 saja.
  - **Mode Mendalam (35–45 menit):** Tambahkan **Pertanyaan Lanjutan (*Probe*)** pada topik yang jawabannya menarik atau butuh contoh konkret.

### Skrip Pembuka (30 Detik) & Izin Dokumentasi
> *"Selamat pagi/siang, Dok/Ibu. Terima kasih banyak sudah meluangkan waktu. Saya Hikari dari tim mahasiswa ITS dan dosen Biologi UNJ yang sedang menyusun rancangan sistem pemantauan kandang dan skrining awal tanda penyakit ternak untuk kompetisi inovasi pangan. Hari ini kami sama sekali tidak mau menguji hal teknis soal ayam, melainkan ingin belajar dari pengalaman Ibu sehari-hari di Dinas saat menerima laporan peternak, mendampingi mereka, dan melihat pola kerja di lapangan. Boleh izin saya mencatat dan—jika Ibu berkenan—merekam suara hanya untuk rangkuman internal kami? Untuk penulisan di laporan, apakah Ibu lebih nyaman ditulis sebagai jabatan saja secara anonim, atau boleh mencantumkan instansi?"*

### Panduan *Do & Don't* Selama Wawancara

| Lakukan (*Do*) | Hindari (*Don't*) |
| :--- | :--- |
| Mulai dari cerita pengalaman nyata Ibu di Dinas/Puskeswan (bahkan jika contohnya kasus sapi). | Menanyakan detail teknis broiler (misal ambang THI, FCR, atau gejala spesifik ayam). |
| Gunakan pertanyaan terbuka (*"Biasanya bagaimana..."*, *"Bisa ceritakan pengalaman..."*). | Bertanya opini basa-basi (*"Menurut Ibu alat kami bagus tidak?"* atau *"Mau pakai tidak?"*). |
| Dengarkan 80%, bicara 20%; biarkan jeda 2–3 detik setelah Ibu selesai menjawab agar cerita mengalir. | Menjelaskan arsitektur teknis BROVER (`edge-cloud`, `INT8`, sensor) di awal wawancara. |
| Catat **kata kunci persis** atau cerita konkret yang diucapkan Ibu sebagai bukti lapangan. | Mengarahkan jawaban agar seolah-olah setuju dengan fitur yang sudah kita buat. |
| Pastikan menyebut BROVER sebagai **alat skrining dan pemantauan** (bukan alat diagnosis, bukan alat biosekuriti). | Mengklaim BROVER bisa menggantikan pemeriksaan dokter hewan atau mempercepat deteksi sebelum ada data uji. |

---

## 2. Framework Wawancara yang Digunakan

Dokumen ini menggunakan gabungan **3 prinsip sederhana** yang saling melengkapi:

1. ***The Mom Test* (Rob Fitzpatrick):**
   - **Inti:** Jangan bertanya soal masa depan atau pujian atas ide kita; tanyakan **kejadian masa lalu dan pengalaman nyata** narasumber. Cerita nyata jauh lebih jujur dan kuat dijadikan bukti riset daripada opini sopan.
2. **Alur 4 Tahap *Experience Funnel*:**
   - Mengalir dari yang paling ringan ke yang paling strategis:
     - **Tahap 1 — Perkenalan & Konteks (Q1):** Membangun kenyamanan dan memetakan kewenangan Dinas.
     - **Tahap 2 — Pengalaman Masalah Nyata (Q2–Q3):** Menggali pola keterlambatan laporan dan pengobatan mandiri di lapangan.
     - **Tahap 3 — Bukti Laporan & Batas Etika (Q4–Q6):** Memvalidasi bukti apa yang berguna untuk dokter hewan dan pagar etika yang wajib dijaga.
     - **Tahap 4 — Perilaku Peternak & Peluang Kolaborasi (Q7–Q10):** Menggali hambatan privasi, biosekuriti, adopsi kebiasaan baru, serta pintu kolaborasi uji coba Dinas.
3. **Unsur *Specific & Relevant* (dari SMART) pada Alasan & Target Bukti:**
   - Kerangka **SMART** (*Specific, Measurable, Achievable, Relevant, Time-bound*) ideal untuk merumuskan target kinerja, namun kurang luwes jika dijadikan bentuk kalimat wawancara kualitatif. Karena itu, unsur **Specific** dan **Relevant**-nya diterapkan pada **alasan pertanyaan** dan **target bukti terukur** yang dipetakan langsung ke bab tertentu di Concept, Proposal, serta Rubrik Penilaian Juri ([02 Buku Pedoman Hackathon 2026.pdf](../02%20Buku%20Pedoman%20Hackathon%202026.pdf), Hal. 5).

---

## 3. Daftar 10 Pertanyaan Wawancara (Termasuk Perkenalan)

### Tahap 1 — Perkenalan & Konteks Kewenangan Dinas

#### Q1. Perkenalan & Peran Sehari-hari di Dinas
- **Pertanyaan Utama (Siap Ucap):**
  > *"Sebagai perkenalan, boleh cerita sedikit mengenai tugas sehari-hari Ibu sebagai Medik Veteriner Ahli Muda di Dinas, dan secara umum gambaran peternakan—termasuk unggas—yang biasa Ibu temui di wilayah kerja Dinas?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Kalau untuk layanan pengaduan peternak sehari-hari, apakah biasanya langsung masuk ke Puskeswan atau lewat petugas lapangan dulu?"*
- **Framework & Alasan Kuat:**
  - *Experience Funnel (Warm-up)* + *Specific (SMART)*.
  - Memulai dari zona nyaman narasumber agar suasana cair dan tidak terasa seperti wawancara teknis. Secara substantif, jawaban ini memastikan kita menulis peran dan kewenangan Dinas/Puskeswan secara **akurat sesuai realitas lapangan**, bukan sekadar menyalin Renstra.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Struktur nyata layanan kesehatan hewan di Dinas (peran Medik Veteriner, Puskeswan, petugas lapangan) dan keberadaan populasi/peternak unggas binaan.
  - **Masuk ke:** Proposal Bab 2.1 (Tabel 1 Calon Pengguna) & Bab 2.4; Concept Bab 9.6 (Calon Mitra Uji Lapangan). *Rubrik: Relevansi Solusi (25%).*

---

### Tahap 2 — Pengalaman Masalah Nyata di Lapangan

#### Q2. Alur & Waktu Pelaporan Penyakit oleh Peternak Rakyat
- **Pertanyaan Utama (Siap Ucap):**
  > *"Dari pengalaman Ibu selama bertugas di Dinas—boleh dari kasus sapi maupun ternak lain—biasanya di kondisi seperti apa dan lewat jalur apa peternak rakyat baru menghubungi dokter hewan saat ternaknya mulai terlihat tidak sehat?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Apakah lebih sering mereka melapor saat gejala baru muncul, atau justru saat kondisinya sudah cukup berat? Kira-kira apa penyebabnya menurut pengamatan Ibu?"*
- **Framework & Alasan Kuat:**
  - *The Mom Test (Fakta Masa Lalu)* + *Experience Funnel (Problem Discovery)*.
  - Menguji asumsi dasar proyek bahwa peternak rakyat jarang mencatat kondisi harian dan cenderung terlambat melapor ke dokter hewan. Karena ditanyakan lintas komoditas berdasarkan pengalaman langsung, narasumber dapat menjawab sangat lancar tanpa terbebani detail unggas.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Kanal pelaporan aktual (WA/telepon/datang langsung), pola keterlambatan pelaporan, dan alasan praktisnya di lapangan.
  - **Masuk ke:** Proposal Bab 1 (Executive Summary) & Bab 2.1 (Rumusan Masalah #1); Concept Bab 3 (Akar Masalah). *Rubrik: Relevansi Solusi (25%).*

#### Q3. Pengalaman Menghadapi Pengobatan & Antibiotik Mandiri
- **Pertanyaan Utama (Siap Ucap):**
  > *"Dalam pengalaman Ibu mendampingi peternak di lapangan, seberapa sering Ibu menemui peternak yang sudah mencoba mengobati sendiri atau membeli obat dan antibiotik lebih dulu sebelum melapor ke Dinas, dan biasanya apa pertimbangan mereka?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Dampak apa yang paling sering Ibu rasakan saat menangani kasus ternak yang sebelumnya sudah diberi obat sendiri oleh peternaknya?"*
- **Framework & Alasan Kuat:**
  - *The Mom Test (Perilaku Nyata)* + *Relevant (SMART)*.
  - Proposal dan Concept BROVER mengutip jurnal Sunandar dkk. (2024) bahwa pemberian antibiotik di peternakan mandiri hampir selalu dilakukan tanpa dokter hewan. Pengalaman langsung Medik Veteriner Dinas memberi **triangulasi data primer lokal** yang jauh memperkuat bobot masalah di mata juri.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Konfirmasi lapangan mengenai kebiasaan pengobatan/antibiotik mandiri, pemicunya (misal akses dokter hewan, biaya, kebiasaan toko pakan/obat), dan dampaknya saat dokter hewan menangani kasus.
  - **Masuk ke:** Proposal Bab 1; Concept Bab 3 & Bab 9.4 (Etika Veteriner & Risiko AMR). *Rubrik: Relevansi Solusi (25%).*

---

### Tahap 3 — Kebutuhan Bukti Laporan & Batas Etika Dokter Hewan

#### Q4. Informasi yang Paling Sering Kurang Saat Laporan Jarak Jauh
- **Pertanyaan Utama (Siap Ucap):**
  > *"Waktu peternak mengirim laporan awal lewat WhatsApp atau telepon sebelum Ibu sempat turun ke kandang, informasi apa yang paling sering kurang atau membingungkan sehingga menyulitkan Ibu menilai seberapa darurat situasinya?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Pernah tidak Ibu menerima foto atau cerita yang kurang jelas dari peternak—kira-kira apa yang paling sering harus Ibu tanyakan balik lewat chat?"*
- **Framework & Alasan Kuat:**
  - *The Mom Test (Gali Rasa Sakit Nyata Sebelum Bicara Solusi)*.
  - Ini pertanyaan kunci untuk memvalidasi **masalah di sisi penerima laporan (dokter hewan)** sebelum menyebut fitur BROVER. Jawaban Ibu memberi bukti nyata mengapa sekadar chat bebas peternak tidak cukup dan mengapa "bukti terstruktur" dibutuhkan.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Daftar informasi krusial yang sering hilang pada laporan awal (misalnya riwayat beberapa hari terakhir, jumlah ternak terdampak, foto yang jelas, perubahan makan/minum, atau kondisi kandang).
  - **Masuk ke:** Proposal Bab 2.1 (Tabel 1) & Bab 2.2; Concept Bab 4 (Fitur 4 — Panel Laporan Dokter Hewan). *Rubrik: Relevansi (25%) & Kebaruan (30%).*

#### Q5. Bukti Awal & Format Laporan yang Paling Membantu Triase Kunjungan
- **Pertanyaan Utama (Siap Ucap):**
  > *"Menurut pengalaman praktik Ibu sebagai dokter hewan, seandainya sebelum kunjungan sudah ada ringkasan harian sederhana—misalnya foto perubahan kotoran ternak, catatan suhu dan pengapnya udara kandang, serta tren makan-minum dan kematian beberapa hari terakhir—bagian mana yang paling membantu Ibu menentukan prioritas penanganan, dan lebih nyaman diterima lewat ringkasan WhatsApp atau file PDF?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Apakah ada satu informasi sederhana lain yang wajib ikut tertulis di ringkasan laporan seperti itu supaya Ibu langsung mendapat gambaran utuh?"*
- **Framework & Alasan Kuat:**
  - *Specific & Relevant (SMART)* + *Solution Validation Non-Teknis*.
  - Memvalidasi langsung elemen inti **Laporan 1-Klik BROVER** (foto feses, data udara, tren harian makan/minum/deplesi, serta kanal WA vs PDF) dari sudut pandang dokter hewan pengguna, sekaligus membuka peluang menangkap satu kebutuhan lapangan tambahan yang belum terpikir oleh tim TI.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Peringkat manfaat tiap jenis bukti awal (foto kotoran, kondisi udara, tren harian), preferensi format kirim (WA vs PDF), dan saran tambahan isi laporan.
  - **Masuk ke:** Proposal Bab 2.2 (Solusi dan Teknologi); Concept Bab 4 (Fitur 4, Panel 3–4). *Rubrik: Kelayakan Teknis (20%) & Relevansi (25%).*

#### Q6. Batasan Etika Alat Skrining Digital agar Tidak Salah Dipakai
- **Pertanyaan Utama (Siap Ucap):**
  > *"Kalau suatu saat peternak memakai alat bantu digital di kandang untuk menyaring tanda-tanda awal gangguan kesehatan ternak, menurut pengalaman Ibu sebagai dokter hewan, batasan apa yang wajib dijaga supaya alat tersebut tidak disalahpahami peternak sebagai pengganti dokter hewan?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Dari sisi bahasa tampilan di aplikasi untuk peternak, kalimat atau fitur seperti apa yang menurut Ibu justru berisiko membuat peternak makin berani mengobati sendiri?"*
- **Framework & Alasan Kuat:**
  - *Experience Funnel (Governance & Safety)* + *Anti-Overclaim Alignment*.
  - Salah satu kekuatan pembeda BROVER adalah kejujuran veteriner: **skrining gejala, bukan alat diagnosis, dan tidak menampilkan resep/dosis antibiotik**. Validasi langsung dari Medik Veteriner Dinas membuat desain antarmuka triase 3 tombol dan pagar etika BROVER jauh lebih kredibel di hadapan juri.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Batasan etika dan bahasa peringatan yang direkomendasikan dokter hewan (larangan diagnosis otomatis, larangan saran obat/antibiotik, kewajiban verifikasi dokter hewan).
  - **Masuk ke:** Proposal Bab 1 & Bab 2.2; Concept Bab 1 (Catatan Penyelarasan Veteriner) & Bab 9.4 (Tabel Risiko #2 Etika Veteriner). *Rubrik: Kelayakan Teknis (20%) & Relevansi (25%).*

---

### Tahap 4 — Perilaku Peternak, Biosekuriti, & Peluang Kolaborasi Uji Coba

#### Q7. Psikologi Privasi Data & Keengganan Peternak Melapor
- **Pertanyaan Utama (Siap Ucap):**
  > *"Dari pengalaman Ibu berinteraksi langsung dengan peternak, apakah sering ada rasa khawatir atau sungkan dari mereka ketika diminta mencatat atau membagikan data kondisi kandang—misalnya takut dianggap kandangnya sedang bermasalah atau takut menimbulkan konsekuensi tertentu?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Biasanya bagaimana cara Ibu atau tim Dinas membangun kepercayaan supaya peternak mau terbuka saat ada gejala di kandangnya?"*
- **Framework & Alasan Kuat:**
  - *The Mom Test (Realitas Psikologi Pengguna)*.
  - Di BROVER, laporan ke dokter hewan dirancang **tidak terkirim otomatis**, melainkan hanya terkirim bila peternak menekan tombol kirim (*explicit consent*). Jawaban Ibu menguji apakah kekhawatiran privasi tersebut memang nyata di lapangan dan memberi masukan cara pendekatan komunikasi saat uji coba.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Hambatan kepercayaan/privasi peternak terhadap pencatatan dan pelaporan data kandang, serta cara membangun rasa aman bagi peternak.
  - **Masuk ke:** Concept Bab 4 (Fitur 4 — *Explicit Consent*) & Bab 9.4 (Mitigasi Risiko Penerimaan Peternak); Proposal Bab 2.3 (Langkah 4 Tindak Lanjut). *Rubrik: Potensi Pasar & Model Bisnis (15%).*

#### Q8. Pengalaman Biosekuriti Keluar-Masuk Kandang & Sanitasi Realistis
- **Pertanyaan Utama (Siap Ucap):**
  > *"Secara umum di kesehatan hewan, kekhawatiran apa yang paling sering muncul kalau ada orang luar atau peralatan yang masuk ke kandang, dan kebiasaan sanitasi sederhana apa yang menurut pengalaman Ibu paling realistis untuk rutin dipatuhi anak kandang?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Kalau sebuah alat ditaruh tetap di satu kandang saja dan baru dipindahkan setelah satu siklus selesai serta dibersihkan menyeluruh, apakah menurut Ibu itu sudah sejalan dengan kekhawatiran peternak di lapangan?"*
- **Framework & Alasan Kuat:**
  - *Experience Funnel (Operational Reality)* + *Relevant (SMART)*.
  - Memvalidasi kebijakan operasional BROVER—**`1 Unit = 1 Kandang`**, larangan sewa antarfarm jangka pendek, dan SOP sanitasi alat—berdasarkan prinsip kesehatan hewan praktis tanpa harus membahas teknis robotika secara rumit.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Kekhawatiran penularan lintas kandang (*fomite*) di lapangan dan standar langkah sanitasi praktis yang paling mungkin dipatuhi anak kandang sehari-hari.
  - **Masuk ke:** Concept Bab 9.2 G (Protokol Pemindahan Unit) & Risiko R05; Proposal Tabel 10 (SOP Sanitasi & Protokol Pemindahan Unit). *Rubrik: Kelayakan Teknis (20%).*

#### Q9. Faktor Keberhasilan & Kegagalan Adopsi Alat/Kebiasaan Baru oleh Peternak
- **Pertanyaan Utama (Siap Ucap):**
  > *"Selama Ibu mendampingi peternak rakyat, pendekatan seperti apa yang biasanya berhasil membuat mereka mau mencoba kebiasaan atau alat bantu baru, dan sebaliknya, apa alasan paling sering yang membuat alat atau pencatatan akhirnya berhenti dipakai?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Di wilayah kerja Dinas, apakah kendala seperti sinyal internet di kandang atau kebiasaan kerja harian yang padat sering jadi penghambat pencatatan digital?"*
- **Framework & Alasan Kuat:**
  - *The Mom Test (Bukti Adopsi & Churn di Masa Lalu)*.
  - Menguji 3 keputusan besar model bisnis dan produk BROVER: (1) mengapa perlu jalur masuk ringan **BROVER Saku** sebelum **BROVER Kandang**, (2) mengapa inti sistem wajib berjalan **tanpa internet (*offline-first*)**, dan (3) peran pendampingan lapangan pada blok *Customer Relationships* BMC.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Faktor pendorong adopsi (pendampingan, bukti manfaat nyata, kemudahan pakai) dan penyebab alat ditinggalkan (ribet, butuh sinyal, tidak sesuai rutinitas kandang).
  - **Masuk ke:** Proposal Bab 2.4 (Potensi Pasar & Model Bisnis) & Bab 3 (BMC — *Channels* & *Customer Relationships*); Concept Bab 9.1. *Rubrik: Potensi Pasar & Model Bisnis (15%).*

#### Q10. Alur Kolaborasi Uji Coba Dinas & Rujukan Bidang Unggas
- **Pertanyaan Utama (Siap Ucap):**
  > *"Sebagai penutup, jika kami dari tim mahasiswa dan dosen ingin mengajukan uji coba terbatas alat pemantauan kandang ayam broiler di wilayah kerja Dinas—tanpa mengganggu operasional rutin—bagaimana biasanya alur surat atau bentuk kolaborasi yang paling nyaman bagi Dinas, dan apakah ada rekan sejawat Ibu di Dinas atau Puskeswan yang biasa menangani unggas yang bisa kami ajak berdiskusi juga?"*
- **Pertanyaan Lanjutan (*Probe*):**
  > *"Untuk tahap awal, dokumen ringkas seperti apa yang biasanya dibutuhkan pimpinan Dinas sebelum menyetujui penjajakan kerja sama atau pengenalan ke peternak binaan?"*
- **Framework & Alasan Kuat:**
  - *Actionable Next Step (The Mom Test)* + *Specific & Time-bound Goal (Target Bulan 1–2)*.
  - Menjawab langsung **Celah Prioritas P0 #2** di [EVALUASI_ULANG_BROVER.md](../08_Evaluasi_Proyek/EVALUASI_ULANG_BROVER.md) (penjajakan surat kesediaan uji coba Bulan 2), menghormati spesialisasi narasumber (sapi) sambil membuka akses sopan ke rekan sejawat unggas dan peternak binaan.
- **Target Bukti & Peta ke Dokumen:**
  - **Bukti yang dicari:** Alur administrasi/persuratan resmi Dinas, pihak penandatangan yang tepat, peran realistis Dinas saat pilot, dan kontak/arahan ke dokter hewan unggas atau peternak binaan.
  - **Masuk ke:** Proposal Bab 2.4 & Bab 4.1 (Kegiatan #10); Concept Bab 9.6 (Tabel Kesepakatan Tertulis & Langkah Bulan 1–2). *Rubrik: Relevansi (25%) & Potensi Pasar/Hilirisasi (15%).*

---

## 4. Ringkasan Cepat 10 Pertanyaan (Mode Baca Cepat Saat Wawancara)

Gunakan daftar ringkas ini di layar HP/catatan saat wawancara berlangsung agar percakapan tetap mengalir alami:

1. **Perkenalan:** Tugas sehari-hari Ibu di Dinas/Puskeswan & gambaran umum peternakan (termasuk unggas) di wilayah kerja?
2. **Alur Lapor:** Biasanya di tahap apa & lewat jalur apa peternak rakyat baru melapor saat ternaknya bermasalah?
3. **Obat Mandiri:** Seberapa sering peternak sudah memberi obat/antibiotik sendiri sebelum melapor, dan apa alasannya?
4. **Celah Chat/WA:** Saat laporan awal masuk lewat WA/telepon, info apa yang paling sering kurang buat menilai kedaruratan?
5. **Bukti & Format:** Dari foto kotoran, suhu/udara kandang, atau tren makan-minum-kematian, mana yang paling membantu triase—dan lebih enak via WA atau PDF?
6. **Batas Etika:** Batasan apa yang wajib dijaga alat skrining digital agar tidak dianggap pengganti dokter hewan?
7. **Privasi Peternak:** Apakah peternak sering ragu/takut membagikan data kandang ke Dinas/pihak luar, dan bagaimana membangun kepercayaannya?
8. **Biosekuriti:** Kekhawatiran apa saat orang/alat keluar-masuk kandang, dan kebiasaan sanitasi apa yang realistis dipatuhi anak kandang?
9. **Adopsi Alat:** Apa yang biasanya membuat peternak rakyat mau pakai kebiasaan/alat baru, dan apa yang sering bikin akhirnya berhenti dipakai?
10. **Kolaborasi Dinas:** Bagaimana alur izin/kolaborasi uji coba yang nyaman bagi Dinas, dan adakah rekan sejawat bidang unggas yang bisa kami ajak diskusi?

---

## 5. Lembar Catatan Cepat (*Field Note Sheet* — Diisi Saat/Setelah Wawancara)

- **Tanggal & Durasi Wawancara:** `____ / ____ / 2026` | `____ menit`
- **Format:** `[ ] Tatap muka` / `[ ] Daring`
- **Instansi / Unit Kerja:** `________________________________________`
- **Persetujuan Penulisan Sumber di Proposal/Concept:**
  - `[ ]` Boleh menyebut jabatan + nama instansi (tanpa nama pribadi)
  - `[ ]` Hanya jabatan umum secara anonim (*"Medik Veteriner Ahli Muda Dinas Peternakan"*)
  - `[ ]` Boleh menyebut nama lengkap & jabatan

| No | Poin Kunci / Cerita Konkret Narasumber | Kutipan Penting (Jika Ada) | Dampak ke Desain / Dokumen BROVER |
| :-: | :--- | :--- | :--- |
| Q1 | | | |
| Q2 | | | |
| Q3 | | | |
| Q4 | | | |
| Q5 | | | |
| Q6 | | | |
| Q7 | | | |
| Q8 | | | |
| Q9 | | | |
| Q10 | | | |

---

## 6. Panduan Integrasi Pasca-Wawancara ke Concept & Proposal

Setelah wawancara selesai dan Lembar Catatan Cepat terisi, integrasi dilakukan **hanya berdasarkan fakta yang benar-benar disampaikan narasumber** (tanpa melebih-lebihkan atau mengklaim validasi teknis unggas yang tidak beliau sampaikan):

1. **Ke [PROJECT_CONCEPT_BROVER.md](../06_Project_Concept_BROVER/PROJECT_CONCEPT_BROVER.md):**
   - Tambahkan sub-bagian ringkas **"Hasil Wawancara Lapangan Awal (Medik Veteriner Ahli Muda Dinas)"** pada **Bab 3** (validasi akar masalah pelaporan & pengobatan mandiri) serta perbarui catatan kesesuaian **Fitur 4 (Laporan 1-Klik)**, **Bab 9.4 (Etika & Privasi)**, dan **Bab 9.6 (Alur Kesepakatan Tertulis Dinas)**.
   - Cantumkan keterangan sumber secara jujur sesuai standar dokumen: *"Wawancara lapangan Tim Asprak dengan Medik Veteriner Ahli Muda [sesuai izin anonimitas], November 2026."*
2. **Ke [PROPOSAL_SOURCE.md](../09_Proposal/sumber/PROPOSAL_SOURCE.md) → [PROPOSAL_BROVER_DRAFT.md](../09_Proposal/PROPOSAL_BROVER_DRAFT.md):**
   - Karena batas kata proposal ketat (**Executive Summary ≤ 500 kata**, saat ini `480`; **Bab 2 ≤ 1.000 kata**, saat ini `992`; **Bab 4.2 ≤ 250 kata**, saat ini `246`), masukkan temuan wawancara secara **sangat padat (1–2 kalimat tajam)** di Bab 2.1/2.4 atau ganti kalimat yang kurang kuat agar total kata tetap aman di bawah batas maksimum.
   - Prioritaskan 2 bukti paling bernilai bagi juri: (a) konfirmasi kebutuhan **bukti terstruktur** dan batas non-diagnosis dari dokter hewan Dinas, serta (b) kejelasan **alur penjajakan kolaborasi uji coba Dinas** pada Bulan 1–2.
3. **Tindak Lanjut Nyata (Jika Q10 Membuka Rujukan Unggas):**
   - Jika narasumber merekomendasikan rekan sejawat bidang unggas atau peternak binaan, segera buat daftar pertanyaan lanjutan khusus teknis broiler untuk sesi wawancara tahap kedua bersama narasumber unggas tersebut.
