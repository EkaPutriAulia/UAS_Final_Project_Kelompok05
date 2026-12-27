# BAB III. Peta dan catatan iterasi

### 3.1 Peta iterasi

Tabel 13. Peta iterasi

| Iterasi | Tujuan | Driver | Elemen | Materi / keluaran |
|---|---|---|---|---|
| 1 | Struktur dan integrasi proses | ASR-01, QA-05, CRN-01 | Seluruh sistem | Gaya dan modul |
| 2 | Keamanan akses | ASR-02, QA-01 | Lapisan akses | RBAC, audit |
| 3 | Integritas data | ASR-03, QA-02, B1, B3 | Data dan domain | Transaksi, State |
| 4 | Keandalan dan kinerja | QA-03, QA-04, T3, O1, O2 | Proses latar, deployment | Antrean, backup |

### 3.2 Catatan iterasi 1

Tanggal: [tanggal]   |   Rujukan hasil iterasi sebelumnya: Belum ada; masukan dari UTS

#### Langkah 2. Tujuan iterasi dan driver terpilih

Tabel 14. Langkah 2. Tujuan iterasi dan driver terpilih

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Menetapkan struktur yang menyatukan lima proses KKN. |
| ID driver dan alasan pemilihan | ASR-01 dan QA-05; konflik antara kemandirian modul dan kesederhanaan operasi. |

#### Langkah 3. Elemen yang disempurnakan

Tabel 15. Langkah 3. Elemen yang disempurnakan

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| Seluruh sistem | Proses tersebar di formulir, berkas fisik, dan grup |

#### Langkah 4. Konsep desain dan alternatif

Tabel 16. Langkah 4. Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| ASR-01 | A: Modular monolith | Transaksi satu DB, operasi sederhana | Skala seluruh aplikasi | Dipilih |
| ASR-01 | B: Microservices | Gangguan terisolasi | Transaksi lintas layanan rumit | Tidak |
| QA-05 | A: Layered | Tanggung jawab terpisah | Latensi lewat lapisan | Dipilih |
| QA-05 | B: Event-driven penuh | Kopling rendah | Sulit dilacak, konsistensi tertunda | Tidak |

Penilaian berbobot UTS memberi 4,35 untuk modular monolith dan 3,65 untuk microservices. Event hanya dipakai terbatas untuk notifikasi.

#### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

Tabel 17. Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| Presentation | REST controller, autentikasi | HTTPS/REST |
| Application | Enam modul layanan | Interface per modul |
| Domain dan Infrastructure | Aturan, akses data, sistem luar | Repository, Adapter |

#### Langkah 6. Sketsa view dan keputusan desain

#### Sketsa hasil iterasi

![it1](../diagram/it1.png)

Gambar 2. Sketsa iterasi 1 • ASR-01, QA-05, CRN-01 • Sketsa konseptual.

Tabel 18. Gambar 2. Sketsa iterasi 1

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| Modular monolith | ASR-01 | Integrasi dan konsistensi | ADR-001 |
| Layered | QA-05 | Pemisahan tanggung jawab | ADR-001 |
| Enam modul | CRN-01 | Mengikuti proses bisnis | ADR-001 |

#### Langkah 7. Analisis dan tinjauan

Tabel 19. Langkah 7. Analisis dan tinjauan

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| ASR-01 | Selesai | Modul saling terhubung | Uji integrasi |
| QA-05 | Sebagian | Batas modul | Uji perubahan aturan |
| CRN-01 | Selesai | Peta modul | Review dependensi |

Struktur dasar ditetapkan; iterasi 2 melindungi akses.

### 3.2 Catatan iterasi 2

Tanggal: [tanggal]   |   Rujukan hasil iterasi sebelumnya: Iterasi 1 (modular monolith berlapis)

#### Langkah 2. Tujuan iterasi dan driver terpilih

Tabel 20. Langkah 2. Tujuan iterasi dan driver terpilih

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Membatasi akses sesuai peran dan kepemilikan data. |
| ID driver dan alasan pemilihan | ASR-02/QA-01 (pendorong keamanan); konflik keamanan dengan waktu respons. |

#### Langkah 3. Elemen yang disempurnakan

Tabel 21. Langkah 3. Elemen yang disempurnakan

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| Presentation | Belum ada kebijakan akses |
| Modul domain | Belum ada cek kepemilikan |

#### Langkah 4. Konsep desain dan alternatif

Tabel 22. Langkah 4. Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| QA-01 | A: RBAC terpusat + cek kepemilikan | Konsisten dan dapat diaudit | Matriks peran dirawat | Dipilih |
| QA-01 | B: Cek izin per halaman | Cepat dibuat | Mudah terlewat | Tidak |
| CRN-02 | A: Audit log di basis data | Satu transaksi dengan data | Penyimpanan bertambah | Dipilih |
| CRN-02 | B: Log berkas server | Ringan | Sulit ditelusuri | Tidak |

RBAC dari ADR-002 dilengkapi cek kepemilikan: DPL hanya kelompok bimbingannya, desa hanya wilayahnya.

#### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

Tabel 23. Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| Autentikasi | Verifikasi identitas | login(), verifikasiToken() |
| RBAC Policy | Peran dan kepemilikan | boleh(user, aksi, objek) |
| AuditLogger | Catat penolakan dan perubahan | catat(event) |

#### Langkah 6. Sketsa view dan keputusan desain

#### Sketsa hasil iterasi

![it2](../diagram/it2.png)

Gambar 3. Sketsa iterasi 2 • QA-01, CRN-02 • Sketsa konseptual.

Tabel 24. Gambar 3. Sketsa iterasi 2

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| RBAC | ASR-02 | Least privilege | ADR-002 |
| Cek kepemilikan | QA-01 | Cegah akses data pihak lain | ADR-002 |
| Audit log | CRN-02 | Keterlacakan | ADR-002 |

#### Langkah 7. Analisis dan tinjauan

Tabel 25. Langkah 7. Analisis dan tinjauan

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| QA-01 | Sebagian | Desain kebijakan | Uji tiap peran |
| CRN-02 | Selesai (desain) | Tabel audit | Uji isi log |

Akses dirancang; iterasi 3 menjaga konsistensi data.

### 3.2 Catatan iterasi 3

Tanggal: [tanggal]   |   Rujukan hasil iterasi sebelumnya: Iterasi 2 (RBAC dan audit)

#### Langkah 2. Tujuan iterasi dan driver terpilih

Tabel 26. Langkah 2. Tujuan iterasi dan driver terpilih

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Menjaga data pendaftaran, penempatan, dan nilai tetap konsisten. |
| ID driver dan alasan pemilihan | ASR-03/QA-02 (H,H), B1, B3; konflik validasi ketat dengan kemudahan input. |

#### Langkah 3. Elemen yang disempurnakan

Tabel 27. Langkah 3. Elemen yang disempurnakan

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| Modul Penempatan | Perubahan belum punya persetujuan |
| Modul Penilaian | Riwayat nilai belum ada |
| Basis data | Belum ada aturan integritas |

#### Langkah 4. Konsep desain dan alternatif

Tabel 28. Langkah 4. Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| QA-02 | A: Relasional + transaksi ACID | PK/FK dan rollback | Skema dirancang matang | Dipilih |
| QA-02 | B: Basis data dokumen | Skema fleksibel | Integritas relasi di kode | Tidak |
| B1 | A: State + persetujuan | Transisi terkendali | Kelas bertambah | Dipilih |
| B1 | B: Kolom status bebas | Sederhana | Transisi tidak sah mungkin | Tidak |

Penempatan otomatis hanya usulan; keputusan tetap pada pihak berwenang (B1). Nilai dan audit ditulis dalam satu transaksi.

#### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

Tabel 29. Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| PenempatanService | Usulan dan persetujuan | usulkan(), setujui() |
| GradingService | Hitung dan kunci nilai | finalize(periode) |
| Repository | Transaksi dan constraint | commit(), rollback() |

#### Langkah 6. Sketsa view dan keputusan desain

#### Sketsa hasil iterasi

![it3](../diagram/it3.png)

Gambar 4. Sketsa iterasi 3 • QA-02, B1, B3 • Sketsa konseptual.

Tabel 30. Gambar 4. Sketsa iterasi 3

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| PostgreSQL + transaksi | ASR-03 | Konsistensi | ADR-003 |
| State pendaftaran | B1 | Status terkendali | ADR-003 |
| Strategy penempatan | QA-05 | Aturan dapat diganti | ADR-001 |

#### Langkah 7. Analisis dan tinjauan

Tabel 31. Langkah 7. Analisis dan tinjauan

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| QA-02 | Sebagian | Desain transaksi | Uji konkurensi |
| B1 | Selesai (desain) | Alur persetujuan | Konfirmasi panitia |
| B3 | Selesai (desain) | Nilai terkunci | Uji perubahan nilai |

Integritas dirancang; iterasi 4 menangani gangguan dan beban.

### 3.2 Catatan iterasi 4

Tanggal: [tanggal]   |   Rujukan hasil iterasi sebelumnya: Iterasi 3 (transaksi dan State)

#### Langkah 2. Tujuan iterasi dan driver terpilih

Tabel 32. Langkah 2. Tujuan iterasi dan driver terpilih

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Menjaga layanan saat koneksi terputus, beban naik, atau server gagal. |
| ID driver dan alasan pemilihan | QA-03, QA-04, T3, O1, O2; konflik keandalan dengan biaya dan kesederhanaan. |

#### Langkah 3. Elemen yang disempurnakan

Tabel 33. Langkah 3. Elemen yang disempurnakan

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| Modul Laporan | Unggah bisa gagal di tengah |
| Proses berat | Memperlambat permintaan |
| Deployment | Belum ada pemulihan |

#### Langkah 4. Konsep desain dan alternatif

Tabel 34. Langkah 4. Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| QA-03 | A: Draf offline + idempotensi | Kirim ulang aman | Logika klien bertambah | Dipilih |
| QA-03 | B: Unggah sekali | Sederhana | Data rawan hilang | Tidak |
| QA-04 | A: Redis + worker | Permintaan tidak menunggu | Komponen operasi bertambah | Dipilih |
| QA-04 | B: Proses sinkron | Sederhana | Lambat saat puncak | Tidak |
| O2 | A: 2 instance, replika, backup | Pemulihan lebih cepat | Biaya bertambah | Dipilih |
| O2 | B: Satu server | Murah | Titik gagal tunggal | Tidak |

Antrean mengikuti U5 dan backup mengikuti ADR-004. Penggunaan server harus diperiksa terhadap kesiapan infrastruktur kampus (T2).

#### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

Tabel 35. Langkah 5. Instans elemen, tanggung jawab dan antarmuka

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| LaporanService | Simpan utuh, cegah duplikasi | kirim(kunci, berkas) |
| Worker | Notifikasi, kompresi, usulan penempatan | prosesJob() |
| BackupJob | Backup dan uji restore | backup(), restore() |

#### Langkah 6. Sketsa view dan keputusan desain

#### Sketsa hasil iterasi

![it4](../diagram/it4.png)

Gambar 5. Sketsa iterasi 4 • QA-03, QA-04, O2 • Sketsa konseptual.

Tabel 36. Gambar 5. Sketsa iterasi 4

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| Rollback + kirim ulang | QA-03, T3 | Tidak tersimpan setengah | ADR-004 |
| Redis + worker | QA-04, O1 | Proses berat asinkron | ADR-005 |
| Backup terpisah | O2 | Pemulihan data | ADR-004 |

#### Langkah 7. Analisis dan tinjauan

Tabel 37. Langkah 7. Analisis dan tinjauan

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| QA-03 | Sebagian | Desain pemulihan | Simulasi gangguan |
| QA-04 | Sebagian | Penalaran desain | Uji beban |
| O2 | Sebagian | Backup dan ekspor | Uji restore |

Semua driver utama punya keputusan; pembuktian menunggu prototipe.
