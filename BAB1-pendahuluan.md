# BAB I. Pendahuluan

### 1.1 Latar belakang dan masalah utama

KKN Tematik Membangun Desa adalah program pengabdian yang menempatkan mahasiswa di desa di bawah bimbingan Dosen Pembimbing Lapangan (DPL). Subsistem Assignment & Assessment mengelola pendaftaran, penempatan desa, bimbingan, laporan kegiatan, dan penilaian. Pengguna utamanya mahasiswa, DPL, panitia/LP2M, dan pemerintah desa.

Menurut wawancara 30 Oktober 2026, pendaftaran menggabungkan formulir daring dan pengumpulan berkas fisik di fakultas; penempatan ditentukan kampus; informasi kelompok dan DPL disebar lewat grup; hasil penilaian diperoleh melalui LPKM. Masalah utama yang diselesaikan: informasi dan proses pelaksanaan KKN belum terintegrasi dalam satu layanan.

Dampak yang teridentifikasi: mahasiswa mencari ulang informasi pada pesan lama (R2); pemantauan DPL terkendala bila laporan tidak berkala (R3); dokumen belum lengkap, data tidak sesuai, atau perubahan penempatan belum diperbarui dapat terjadi (R4).

Bukti lapangan: lima responden, yaitu R1 dan R2 (mahasiswa), R3 (DPL), R4 (panitia), dan R5 (staf TI). Ringkasan ada pada Lampiran B dan folder bukti-data di repository.

### 1.2 Tujuan desain dan jenis proyek (Design Purpose)

Tabel 1. Tujuan desain dan jenis proyek (Design Purpose)

| Aspek | Isian |
|---|---|
| Tujuan desain | Merancang layanan KKN terpadu yang aman, menjaga integritas data, andal, dan mudah dirawat. |
| Jenis proyek | Perancangan ulang (brownfield) dari proses campuran daring, fisik, dan grup pesan; integrasi SIAKAD belum dipastikan. |
| Kedalaman desain | Desain konseptual sampai komponen, antarmuka, dan deployment; tanpa implementasi. |
| Kriteria keberhasilan | ASR-01..03 terlacak ke keputusan dan diagram; tiap driver punya minimal dua alternatif; risiko dan rencana uji tercatat. |

### 1.3 Ruang lingkup dan stakeholder

Termasuk: UC-01 pendaftaran, UC-02 penempatan desa, UC-03 bimbingan, UC-04 laporan kegiatan, dan UC-05 penilaian serta rekapitulasi. Tidak termasuk: implementasi kode, keuangan/pembiayaan, logistik transportasi dan akomodasi, serta integrasi mendalam dengan sistem akademik di luar penyerahan nilai dan data yang diperlukan.

Tabel 2. Ruang lingkup dan stakeholder

| Stakeholder | Peran | Power | Interest | Concern utama |
|---|---|---|---|---|
| S1 Mahasiswa | Peserta | R | T | Status dan informasi jelas |
| S2 DPL | Membimbing, menilai | S-T | T | Pantau laporan, rubrik |
| S3 Panitia/LP2M | Pemilik proses | T | T | Verifikasi, penempatan, rekap |
| S4 Pimpinan | Kebijakan | T | R | Capaian, akuntabilitas |
| S5 Pemerintah desa | Mitra, penilai | S | S | Antarmuka sederhana |
| S6 Tim TI | Operasi | S | T | Pemulihan, pemantauan |
| S7 Biro akademik | SIAKAD | S | R | Format data nilai |

Peta power/interest (T = tinggi, S = sedang, R = rendah) mengikuti tugas A2: Kelola intensif = S2, S3, S5, S6; Jaga kepuasan = S4; Beri informasi = S1; Pantau = S7.
