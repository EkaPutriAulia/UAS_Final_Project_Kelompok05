# BAB IV. Desain arsitektur dan views

### 4.1 Ikhtisar struktur dan views

Arsitektur akhir meneruskan rancangan UTS: modular monolith berlapis dalam satu unit deploy, PostgreSQL untuk data dan audit, Redis serta worker untuk pekerjaan asinkron, dan object storage untuk berkas. SIAKAD bersifat opsional melalui adapter, dengan ekspor manual sebagai cadangan.

#### 4.1.1 Diagram konteks

![context](../diagram/context.png)

Gambar 6. Diagram konteks • T1 • Aktor dan sistem luar.

#### 4.1.2 Gambar arsitektur perangkat lunak

![arch](../diagram/arch.png)

Gambar 7. Blueprint arsitektur perangkat lunak • QA-01..05 • Panah = arah pemanggilan.

#### 4.1.3 Pemetaan views

Tabel 38. Pemetaan views

| View | Diagram / nomor gambar | Driver / uraian |
|---|---|---|
| Logical | Class diagram / Gambar 9 | Struktur domain; UC-01..05 |
| Development | Component, package / Gambar 10, 11 | Modifiabilitas; QA-05, CRN-01 |
| Process | Sequence, activity, state / Gambar 12 dst. | Alur, status, transaksi |
| Physical | Deployment / Gambar 15 | Alokasi; QA-03, QA-04 |
| +1 Scenario | Use case / Gambar 8 | Fungsi utama; UC-01..05 |

#### 4.1.4 Use case diagram

![usecase](../diagram/usecase.png)

Gambar 8. Use case diagram • UC-01..05 • Autentikasi disertakan semua UC.

#### 4.1.5 Class diagram

![class](../diagram/class.png)

Gambar 9. Class diagram domain • UC-01..05 • Pengembangan class diagram UTS.

#### 4.1.6 Component diagram

![component](../diagram/component.png)

Gambar 10. Component diagram • CRN-01 • Elips = antarmuka; putus-putus = required.

#### 4.1.7 Package diagram

![package](../diagram/package.png)

Gambar 11. Package diagram • QA-05 • Dependensi menuju domain.

#### 4.1.8 Sequence diagram

![sequence](../diagram/sequence.png)

Gambar 12. Sequence diagram finalisasi nilai • UC-05, QA-02 • Prasyarat: admin sudah login.

#### 4.1.9 Activity diagram

![activity](../diagram/activity.png)

Gambar 13. Activity diagram pendaftaran • UC-01, B2 • Swimlane per penanggung jawab.

#### 4.1.10 State machine diagram

![state](../diagram/state.png)

Gambar 14. State machine Pendaftaran • UC-01, UC-02, B1 • Event [guard] / effect.

#### 4.1.11 Deployment diagram

![deploy](../diagram/deploy.png)

Gambar 15. Deployment diagram • QA-03, QA-04 • Lokasi server masih asumsi.

## Gaya, pola, komponen & cloud

### 4.2 Gaya arsitektur dan pola desain terpilih

Tabel 39. Gaya arsitektur dan pola desain terpilih

| Tingkat | Pilihan | Elemen | Driver / alasan / konsekuensi |
|---|---|---|---|
| Gaya arsitektur | Modular monolith | Enam modul, satu deploy, satu DB | ASR-01; skala per modul terbatas |
| Pola arsitektur | Layered | Presentation sampai Infrastructure | QA-05; ada latensi antar lapisan |
| Pola desain 1 | State | Pendaftaran, StatusState | B1; transisi aman, kelas bertambah |
| Pola desain 2 | Strategy | PenempatanService, strategi | QA-05; aturan mudah diganti |
| Pola desain 3 | Observer | EventPublisher, notifier | O3; kopling rendah, alur dipantau |

#### Diagram gaya arsitektur terpilih

![style](../diagram/style.png)

Gambar 16. Gaya arsitektur modular monolith • Acuan [1] • ASR-01.

#### Diagram pola arsitektur terpilih

![layer](../diagram/layer.png)

Gambar 17. Pola arsitektur Layered • Acuan [1] • Utuh = dependensi; putus = realisasi.

#### Diagram kelas pola desain 1

![p_state](../diagram/p_state.png)

Gambar 18. Diagram kelas pola State • B1 • Perilaku mengikuti status.

#### Diagram kelas pola desain 2

![p_strategy](../diagram/p_strategy.png)

Gambar 19. Diagram kelas pola Strategy • QA-05 • Menghasilkan usulan penempatan.

#### Diagram kelas pola desain 3

![p_observer](../diagram/p_observer.png)

Gambar 20. Diagram kelas pola Observer • O3 • Notifikasi mengikuti event.

## Komponen dan alokasi cloud

### 4.3 Rancangan berbasis komponen dan cloud

Tabel 40. Rancangan berbasis komponen dan cloud

| Komponen | Disediakan | Dibutuhkan | Node / model layanan |
|---|---|---|---|
| Web/PWA | Antarmuka dan draf offline | Semua antarmuka modul | Browser; Nginx |
| Akun | IAuth | PostgreSQL | App server |
| Pendaftaran | IPendaftaran | PostgreSQL, object storage | App server |
| Penempatan | IPenempatan | IPendaftaran | App server, worker |
| Bimbingan | IBimbingan | IPenempatan | App server |
| Laporan | ILaporan | IPenempatan, object storage | App server |
| Penilaian | IPenilaian | ILaporan, IAkademik, INotifikasi | App server |
| Notifikasi | INotifikasi | Redis, gateway pesan | Worker |

Tabel 41. Rancangan berbasis komponen dan cloud

| Aspek | Isian |
|---|---|
| Model penerapan cloud | Server kampus atau IaaS cloud; keputusan menunggu pemeriksaan infrastruktur (T2). Gateway pesan sebagai layanan SaaS. IaaS fleksibel tetapi perlu dikelola sendiri. |
| Dampak kualitas & biaya | Dua instance dan replika menaikkan keandalan namun menambah biaya. Skala dilakukan untuk seluruh aplikasi. Biaya belum dihitung. |
| Keamanan & operasi | TLS, RBAC, rate limit, secret di luar kode, audit log, backup terpisah dengan akses terbatas, uji restore, pemantauan, dan ekspor data untuk prosedur manual. |
