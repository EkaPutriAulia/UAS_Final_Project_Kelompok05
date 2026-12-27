# Lampiran A. ADR lengkap

ADR-001 ada pada subbab 5.2. ADR-002 s.d. ADR-005 berikut ini.

#### ADR-002: Role-Based Access Control

Status: Accepted — 31 Oktober 2026

Konteks: Data pribadi, dokumen, dan nilai harus dibatasi (ASR-02).

Alternatif: RBAC terpusat; cek per halaman

Keputusan: RBAC dengan cek kepemilikan dan audit log.

Rasional: Akses konsisten dan mudah diaudit.

Konsekuensi: Peran harus dikelola dan diperiksa berkala.

Rujukan: Iterasi 2; A5

#### ADR-003: Basis data relasional dengan validasi dan transaksi

Status: Proposed — 11 November 2026

Konteks: Data antar tahap saling berkaitan (ASR-03).

Alternatif: Relasional; dokumen

Keputusan: PostgreSQL, PK/FK, validasi, transaksi dengan rollback.

Rasional: Data konsisten dan tanpa duplikasi.

Konsekuensi: Skema dirancang matang; perubahan perlu migrasi.

Rujukan: Iterasi 3; U7

#### ADR-004: Strategi backup dan recovery

Status: Proposed — 11 November 2026

Konteks: Gangguan dapat menghilangkan data (QA-03, O2).

Alternatif: Backup berkala terpisah; tanpa strategi khusus

Keputusan: Backup otomatis, salinan terpisah, uji restore, pemberitahuan gagal simpan.

Rasional: Risiko kehilangan data berkurang.

Konsekuensi: Butuh penyimpanan dan pemantauan; target ≤ 30 menit.

Rujukan: Iterasi 4; U7

#### ADR-005: Antrean asinkron dengan Redis dan worker

Status: Proposed — [tanggal]

Konteks: Lonjakan beban dan pekerjaan berat (QA-04, O1).

Alternatif: Proses sinkron; Redis dan worker

Keputusan: Notifikasi, kompresi, dan usulan penempatan diproses worker.

Rasional: Permintaan pengguna tidak menunggu.

Konsekuensi: Komponen bertambah; status dapat tertunda.

Rujukan: Iterasi 4; U5
