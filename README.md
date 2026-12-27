# Final Project Arsitektur Perangkat Lunak — ADD 3.0

**Arsitektur Sistem Layanan KKN Tematik (Membangun Desa)**, subsistem Assignment & Assessment.
Kelompok 05, Bagian II — Teknik Informatika, Fakultas Ilmu Komputer, Universitas Muslim Indonesia, 2026.

## Anggota

| No | Nama | Stambuk |
|---|---|---|
| 1 | Ashfy Nur Raihana | 13020240222 |
| 2 | Eka Putri Aulia | 13020240235 |
| 3 | Siti Mutiah Nurhaliza | 13020240325 |
| 4 | Nabila Sinta Salsabila | 13020240241 |

## Daftar isi

- [BAB I. Pendahuluan](laporan/BAB1-pendahuluan.md)
- [BAB II. Driver arsitektur](laporan/BAB2-driver-arsitektur.md)
- [BAB III. Iterasi ADD](laporan/BAB3-iterasi-add.md)
- [BAB IV. Desain arsitektur dan views](laporan/BAB4-desain-dan-views.md)
- [BAB V. Evaluasi arsitektur](laporan/BAB5-evaluasi.md)
- [BAB VI. Penutup](laporan/BAB6-penutup.md)
- [Daftar pustaka](laporan/daftar-pustaka.md)
- [Lampiran A. ADR](lampiran/A-adr.md)
- [Lampiran B. Bukti studi kasus](lampiran/B-bukti-studi-kasus.md)
- [Lampiran C. Pembagian tugas](lampiran/C-pembagian-tugas.md)

## ADR

- [ADR-001: Arsitektur modular monolith berlapis](adr/ADR-001.md)
- [ADR-002: Role-Based Access Control](adr/ADR-002.md)
- [ADR-003: Basis data relasional dengan validasi dan transaksi](adr/ADR-003.md)
- [ADR-004: Strategi backup dan recovery](adr/ADR-004.md)
- [ADR-005: Antrean asinkron dengan Redis dan worker](adr/ADR-005.md)

## Struktur folder

```
final-project/
├── README.md
├── laporan/   BAB I–VI dan daftar pustaka
├── adr/       ADR-001 s.d. ADR-005
├── diagram/   gambar PNG dan skrip sumber
└── lampiran/  ADR lengkap, bukti, pembagian tugas
```

Data wawancara asli ada di folder [`bukti-data`](../bukti-data).

## Yang masih harus dilengkapi

- [ ] Nama dosen pengampu: [isi]
- [ ] Tanggal iterasi ADD dan ADR-005
- [ ] Peserta dan tanggal evaluasi
- [ ] PIC dan koordinator pada Lampiran C
- [ ] Tautan commit tiap anggota
- [ ] Sepakati target kualitas yang berbeda antardokumen (pemulihan dan beban uji)
