# BAB II. Driver arsitektur

### 2.1 Kebutuhan fungsional utama (Primary Functionality)

Tabel 3. Kebutuhan fungsional utama (Primary Functionality)

| ID | Use case | Deskripsi | Alasan arsitektural |
|---|---|---|---|
| UC-01 | Pendaftaran peserta | Formulir, berkas, dan verifikasi | Alur campuran daring dan fisik |
| UC-02 | Penempatan desa | Kelompok dan lokasi disetujui pihak berwenang | Konsistensi dan riwayat perubahan |
| UC-03 | Bimbingan dosen | Jadwal, catatan, umpan balik | Akses hanya kelompok bimbingan |
| UC-04 | Laporan kegiatan | Logbook dan laporan akhir | Koneksi terputus, berkas |
| UC-05 | Penilaian dan rekap | DPL dan desa menilai, nilai direkap | Integritas dan audit nilai |

### 2.2 Skenario atribut kualitas dan utility tree

Skenario berikut bersumber dari U2 dan B1 tugas sebelumnya. Angkanya adalah target rancangan, bukan hasil pengukuran; kategori mengacu ISO/IEC 25010.

#### QA-01 • Security • Sumber target: U2 tugas sebelumnya

Tabel 4. QA-01

| Aspek | Isian |
|---|---|
| Sumber | Pengguna tanpa hak |
| Stimulus | Membuka atau mengubah data di luar kewenangan |
| Artefak | Autentikasi, otorisasi, data |
| Lingkungan | Operasi normal |
| Respons | Identitas dan peran diperiksa, ditolak, dicatat |
| Ukuran respons | 100% ditolak; cek ≤ 2 detik; semua penolakan tercatat |

Metode pengukuran QA-01: uji otorisasi tiap peran (Postman/OWASP ZAP).

#### QA-02 • Data integrity (Security: integrity) • Sumber target: U2

Tabel 5. QA-02

| Aspek | Isian |
|---|---|
| Sumber | Mahasiswa, DPL, admin |
| Stimulus | Mengubah data terkait secara bersamaan |
| Artefak | Modul domain dan basis data |
| Lingkungan | Perubahan bersamaan |
| Respons | Validasi, cegah duplikasi, simpan konsisten |
| Ukuran respons | 100% data tervalidasi; simpan ≤ 3 detik; tanpa data ganda |

Metode pengukuran QA-02: uji konkurensi dan data tidak valid.

#### QA-03 • Reliability • Sumber target: U2 dan ADR-004

Tabel 6. QA-03

| Aspek | Isian |
|---|---|
| Sumber | Infrastruktur atau jaringan |
| Stimulus | Server atau koneksi terganggu saat menyimpan |
| Artefak | Aplikasi, basis data, backup |
| Lingkungan | Masa pendaftaran, pelaporan, penilaian |
| Respons | Rollback, status jelas, kirim ulang, pemulihan |
| Ukuran respons | Ketersediaan ≥ 99,5%/bulan; pulih ≤ 30 menit; data terkonfirmasi tidak hilang |

Metode pengukuran QA-03: simulasi putus koneksi dan restore backup.

#### QA-04 • Performance efficiency • Sumber target: B1

Tabel 7. QA-04

| Aspek | Isian |
|---|---|
| Sumber | Pengguna |
| Stimulus | Membuka halaman utama bersamaan |
| Artefak | Dashboard dan pengumuman |
| Lingkungan | 100 pengguna bersamaan |
| Respons | Halaman ditampilkan |
| Ukuran respons | 95% permintaan < 3 detik |

Metode pengukuran QA-04: uji beban k6/JMeter.

#### QA-05 • Maintainability • Sumber target: B1 dan ADR-001

Tabel 8. QA-05

| Aspek | Isian |
|---|---|
| Sumber | Pengelola KKN |
| Stimulus | Aturan penempatan atau rubrik berubah |
| Artefak | Modul terkait |
| Lingkungan | Antar periode |
| Respons | Diubah lewat konfigurasi atau strategi |
| Ukuran respons | Modul tak terkait tidak berubah |

Metode pengukuran QA-05: skenario perubahan aturan pada prototipe.

#### Utility tree

![utility](../diagram/utility.png)

Gambar 1. Utility tree • QA-01..05 • Diagram konseptual; prioritas mengacu U6.

## Prioritas dan daftar driver

### 2.2 Utility tree (prioritas)

Tabel 9. Utility tree (prioritas)

| Atribut | Penyempurnaan | ID QA | Penting / sulit | Alasan |
|---|---|---|---|---|
| Security | Kontrol akses | QA-01 | T / Sedang | Data pribadi dan nilai |
| Data Integrity | Konsistensi | QA-02 | T / Tinggi | Seluruh tahap KKN saling bergantung |
| Reliability | Pemulihan | QA-03 | T / Sedang | Masa pelaporan dan penilaian |
| Performance | Waktu respons | QA-04 | T / Sedang | Lonjakan pendaftaran |
| Maintainability | Modifiabilitas | QA-05 | S / Sedang | Aturan berubah tiap periode |

### 2.3 Kendala (Constraints)

Tabel 10. Kendala (Constraints)

| ID | Kendala | Sumber | Dampak desain |
|---|---|---|---|
| T1 | Integrasi sistem akademik belum dipastikan | R5 | Berjalan mandiri; adapter dan ekspor manual |
| T2 | Sesuai kesiapan infrastruktur kampus | R5 | Sederhana; deployment diverifikasi |
| T3 | Koneksi dapat terputus saat menyimpan | R3, R5 | Transaksi utuh, status, kirim ulang |
| B1 | Penempatan dan DPL ditetapkan kampus | R1, R3, R4 | Alur persetujuan dan riwayat |
| B2 | Syarat ditetapkan; sebagian berkas fisik | R1, R2, R4 | Alur campuran, syarat terkonfigurasi |
| B3 | Komponen nilai dan saluran resmi ditetapkan | R1, R3, R4 | Rubrik konfigurasi; publikasi disetujui |
| O1 | Beban melonjak pada periode tertentu | R5 | Uji beban, proses asinkron |
| O2 | Administrasi tetap jalan saat gangguan | R4, R5 | Backup, ekspor, prosedur alternatif |
| O3 | Menggantikan kanal informasi lama | R1, R2 | Satu sumber resmi, transisi bertahap |

### 2.4 Concern arsitektural

Tabel 11. Concern arsitektural

| ID | Concern | Jenis | Catatan |
|---|---|---|---|
| CRN-01 | Modularitas | R5 | Batas modul per proses |
| CRN-02 | Audit dan logging | R3, R5 | Pelaku, waktu, data lama dan baru |
| CRN-03 | Kegagalan layanan luar | Umum | Timeout dan circuit breaker |
| CRN-04 | Keahlian tim terbatas | A1 | Hindari arsitektur terdistribusi |

### 2.5 Daftar driver terpilih

Tabel 12. Daftar driver terpilih

| ID | Jenis | Ringkasan | Prioritas | Status |
|---|---|---|---|---|
| ASR-01 (UC-01..05) | Fungsional | Integrasi seluruh proses | Tinggi | Selesai (desain) |
| ASR-02 / QA-01 | Kualitas | Keamanan dan hak akses | Tinggi | Sebagian, belum diuji |
| ASR-03 / QA-02 | Kualitas | Integritas data | Tinggi | Sebagian, belum diuji |
| QA-03 | Kualitas | Keandalan | Tinggi | Sebagian, belum diuji |
| QA-04, QA-05 | Kualitas | Kinerja dan modifiabilitas | Sedang-Tinggi | Sebagian |
| T1..O3, CRN-01..04 | Kendala/concern | Batas dan kepedulian | Tinggi | Selesai (desain) |
