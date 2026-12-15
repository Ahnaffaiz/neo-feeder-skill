# Panduan pelaporan & alur input Neo Feeder 4.x

Sumber: halaman **Panduan & Alur Input** (`#/panduan-feeder`) Neo Feeder v4.0.0 (database 3.55),
diekstrak utuh dari bundle aplikasinya. Data mentahnya ada di `assets/panduan-v4.0.0.json`;
perbarui dengan `python3 scripts/katalog_ws.py extract <url-feeder> <folder>`.

Halaman aslinya punya lima tab: (1) Alur Input Bertahap, (2) Kamus & Fungsi Menu,
(3) Penggunaan Web Service — lihat `panduan-webservice.md`, (4) Tips & Validasi Checkpoint,
(5) Pembukaan Periode Lampau (Tipe 1, 2, 3). Admin Prodi (role 6) hanya melihat menu yang
boleh ia buka dan tidak melihat tab Web Service; Admin PT (role 3) melihat semuanya.

**Tanda ✗** di kolom WS = nama yang dicantumkan panduan tetapi **tidak ada** di katalog Web
Service instalasi yang sama. Nama tanpa tanda ada di katalog v4 (sebagian belum terverifikasi
lewat panggilan — lihat tanda 🆕 di `katalog-ws-v4.md`). Memanggilnya membuat request menggantung (lihat `perilaku.md` §1).
Nama yang benar:

| Ditulis panduan | Yang benar di katalog | Catatan |
|---|---|---|
| `GetSkalaNilaiProdi` | `GetListSkalaNilaiProdi` / `GetDetailSkalaNilaiProdi` | |
| `GetPeriodePerkuliahan` | `GetListPeriodePerkuliahan` / `GetDetailPeriodePerkuliahan` | |
| `InsertPenugasanDosen` | — (tidak ada) | Penugasan dosen berasal dari PDDikti pusat; SIAKAD hanya **menarik** lewat `GetListPenugasanDosen` / `GetListPenugasanSemuaDosen` |
| `GetPengguna` | — (tidak ada) | Daftar pengguna hanya lewat UI `#/pengaturan/pengguna` |
| `InsertKRSMahasiswa` (contoh payload tab 3) | `InsertPesertaKelasKuliah` | Record `{id_kelas_kuliah, id_registrasi_mahasiswa}` |
| `InsertNilai` (halaman Web Service) | `UpdateNilaiPerkuliahanKelas` | Nilai di-*update* pada baris peserta kelas, bukan di-insert |

## Prinsip urutan input (hierarki keterikatan relasi)

Data Neo Feeder punya ketergantungan relasi (*foreign key*) yang ketat. Ikuti **Tahap 1 sampai
Tahap 6 secara berurutan** agar pengisian tidak tertolak sistem validasi. Untuk SIAKAD berarti:
modul sinkronisasi tahap N baru boleh Push bila semua induknya dari tahap < N sudah punya ID
Feeder. Rantai ID detailnya ada di `alur-dan-aturan-3.1.md`.

## Tab 1 — Alur input bertahap (roadmap 6 tahap)

### Tahap 1 — Master Referensi & Pengaturan Awal

Menyiapkan skala konversi nilai (A/B/C/D/E) per program studi dan menetapkan tanggal kalender akademik periode perkuliahan.

- Menu: Skala Nilai (`#/bobotnilai`); Periode Perkuliahan (`#/dayatampung`); Pengaturan Periode (`#/pengaturan/periode`)
- WS terkait: `GetSkalaNilaiProdi` ✗, `InsertSkalaNilaiProdi`, `GetPeriodePerkuliahan` ✗, `InsertPeriodePerkuliahan`

### Tahap 2 — Master Dosen & Kurikulum Mata Kuliah

Menetapkan penugasan dosen homebase di semester aktif, membuat master mata kuliah, serta menyusun paket kurikulum semester.

- Menu: Penugasan Dosen (`#/penugasan_dosen`); Mata Kuliah (`#/list_matkul`); Kurikulum (`#/kurikulum`)
- WS terkait: `GetListPenugasanDosen`, `InsertPenugasanDosen` ✗, `GetMataKuliah`, `InsertMataKuliah`, `GetKurikulum`, `InsertKurikulum`

### Tahap 3 — Biodata & Registrasi Mahasiswa

Mendaftarkan biodata mahasiswa baru/pindahan beserta riwayat pendidikan masuk dan nomor registrasi induk.

- Menu: Daftar Mahasiswa (`#/mahasiswa`); Monitoring Akademik (`#/mahasiswa/monitoring-akademik`)
- WS terkait: `GetListMahasiswa`, `InsertBiodataMahasiswa`, `InsertRiwayatPendidikanMahasiswa`

### Tahap 4 — Kelas Perkuliahan, KRS, & Aktivitas MBKM

Membuka kelas perkuliahan reguler, memasang dosen pengampu, mendaftarkan KRS peserta kelas, serta mencatat kegiatan MBKM/Aktivitas Mahasiswa.

- Menu: Kelas Perkuliahan (`#/kelaskuliah`); Aktivitas Mahasiswa & Kampus Merdeka (`#/aktivitasmahasiswa`)
- WS terkait: `GetListKelasKuliah`, `InsertKelasKuliah`, `InsertDosenPengajarKelasKuliah`, `InsertPesertaKelasKuliah`, `InsertAktivitasMahasiswa`

### Tahap 5 — Input Nilai & Hitung Aktivitas Kuliah

Menginput nilai akhir perkuliahan (angka/huruf/indeks), konversi nilai MBKM, dan mengeksekusi perhitungan otomatis beban SKS serta IPS/IPK.

- Menu: Nilai Perkuliahan (`#/nilaikuliah`); Hitung Aktivitas Perkuliahan Mahasiswa (`#/HitungAK`); Konversi Aktivitas Mahasiswa (`#/nilaiaktmhs`)
- WS terkait: `GetListNilaiPerkuliahanKelas`, `UpdateNilaiPerkuliahanKelas`, `GetPerhitunganSKS`, `InsertKonversiKampusMerdeka`

### Tahap 6 — Kelulusan, Rekapitulasi, & Validasi Final

Mencatat mahasiswa lulus/yudisium/keluar, menghitung transkrip kumulatif, memeriksa rekapitulasi checkpoint pelaporan, validasi feeder, dan sinkronisasi ke PDDIKTI.

- Menu: Mahasiswa Lulus / Dropout (`#/mahasiswalulusdo`); Perhitungan Transkrip Angkatan (`#/perhitungan_transkrip_angkatan`); Pelaporan Mahasiswa Per Checkpoint (`#/rekapitulasi/checkpoint`); Pelaporan Mahasiswa Per Checkpoint Detail (`#/rekapitulasi/checkpointparam`); Validasi Feeder (`#/pengaturan/validasifeeder/1`); Sinkronisasi PDDIKTI (`#/synchronize`)
- WS terkait: `GetListMahasiswaLulusDO`, `HitungTranskripAngkatan`, `GetRekapLaporan`


## Tab 2 — Kamus & fungsi menu

Setiap menu aplikasi beserta fungsi utama, prasyarat/aturan pengisian, dan WS yang
dipakainya. Rute ditulis sebagai fragmen URL (`https://<host>/#/<rute>`).

Kolom WS adalah tulisan panduan, bukan daftar lengkap. Contoh: menu Monitoring Akademik di
4.x juga dilayani `GetMonitoringAkademikSummary` / `GetMonitoringAkademikList` (habis, kritis,
waspada, belum AKM) yang tidak disebut panduan.

### Mahasiswa

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Daftar Mahasiswa** (`#/mahasiswa`) | Menyimpan identitas lengkap (NIK, nama ibu kandung, tanggal lahir), data orang tua, riwayat pendidikan prodi, nilai transfer, KRS, KHS, transkrip, hingga prestasi mahasiswa. | Pastikan NIK valid 16 digit dan nama ibu kandung terisi untuk validasi Dukcapil saat sinkronisasi. | `GetListMahasiswa`, `InsertBiodataMahasiswa`, `UpdateRiwayatPendidikanMahasiswa` |
| **Monitoring Akademik** (`#/mahasiswa/monitoring-akademik`) | Memantau status mahasiswa aktif, cuti, non-aktif, batas masa studi, dan perkembangan capaian SKS. | Gunakan filter program studi dan angkatan untuk memudahkan audit data. | `GetAktivitasKuliahMahasiswa` |
| **Daftar Mahasiswa Hapus** (`#/mahasiswa_delete`) | Melihat antrean atau log mahasiswa yang diajukan penghapusan datanya dari sistem. | Penghapusan data mahasiswa hanya dapat dilakukan jika belum terikat transaksi nilai/KRS pada semester lampau yang terkunci. | `DeleteBiodataMahasiswa`, `DeleteRiwayatPendidikanMahasiswa` |

### Dosen

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Daftar Dosen** (`#/dosen`) | Menampilkan biodata dosen, NIDN/NUP, status kepegawaian, riwayat fungsional, kepangkatan, pendidikan formal, sertifikasi, dan penelitian. | Data master dosen bersumber dari PDDikti Pusat (sister/dosen). Penambahan dosen baru diarahkan melalui Sister/PDDIKTI. | `GetListDosen`, `DetailBiodataDosen`, `GetRiwayatPendidikanDosen` |
| **Penugasan Dosen** (`#/penugasan_dosen`) | Menetapkan program studi penugasan dosen untuk semester berjalan beserta nomor surat tugas. | Wajib diisi setiap awal semester sebelum dosen dapat ditugaskan mengajar pada Kelas Perkuliahan. | `GetListPenugasanDosen`, `GetListPenugasanSemuaDosen` |

### Perkuliahan

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Mata Kuliah** (`#/list_matkul`) | Mengelola kode mata kuliah, nama, SKS tatap muka, praktik, lapangan, jenis mata kuliah, dan silabus. | Kode mata kuliah tidak boleh duplikat di prodi yang sama. | `GetMataKuliah`, `InsertMataKuliah`, `UpdateMataKuliah` |
| **Substansi Kuliah** (`#/substansi_matkul`) | Mengelola substansi kuliah yang digunakan dalam aktivitas pembelajaran atau aktivitas mahasiswa. | Gunakan kode dan nama substansi yang konsisten dengan kebutuhan pelaporan program studi. | `GetListSubstansiKuliah`, `InsertSubstansiKuliah`, `UpdateSubstansiKuliah` |
| **Kurikulum** (`#/kurikulum`) | Menyusun paket kurikulum (misal Kurikulum 2024), semester mulai berlaku, aturan SKS wajib/pilihan, dan memetakan mata kuliah ke dalam semester. | Setiap mahasiswa terikat pada 1 kurikulum aktif program studinya. | `GetKurikulum`, `InsertKurikulum`, `GetMatkulKurikulum`, `InsertMatkulKurikulum` |
| **Kelas Perkuliahan** (`#/kelaskuliah`) | Membuat nama kelas (contoh: IF-A), kapasitas, jadwal tatap muka, alokasi dosen pengajar beserta SKS ajarnya, dan pendaftaran peserta kelas (KRS). | Total bobot rencana evaluasi pada kelas harus berjumlah 100% jika menggunakan evaluasi terstruktur. | `GetListKelasKuliah`, `InsertKelasKuliah`, `InsertDosenPengajarKelasKuliah`, `InsertPesertaKelasKuliah` |
| **Nilai Perkuliahan** (`#/nilaikuliah`) | Mengisi nilai angka (0-100), nilai huruf (A, B, C, D, E), dan nilai indeks per mahasiswa pada kelas perkuliahan terkait. | Nilai huruf harus sesuai dengan tabel Skala Nilai Prodi yang berlaku pada semester tersebut. | `GetListNilaiPerkuliahanKelas`, `UpdateNilaiPerkuliahanKelas` |
| **Aktivitas Kuliah Mahasiswa** (`#/aktivitaskuliah`) | Melihat dan mengelola aktivitas perkuliahan mahasiswa per semester, meliputi status mahasiswa, IPS, IPK, SKS semester, dan total SKS. | Pastikan KRS dan nilai semester telah lengkap sebelum menetapkan hasil aktivitas kuliah. | `GetAktivitasKuliahMahasiswa`, `InsertPerkuliahanMahasiswa`, `UpdatePerkuliahanMahasiswa` |
| **Hitung Aktivitas Perkuliahan Mahasiswa** (`#/HitungAK`) | Menghitung beban studi semester mahasiswa secara otomatis dari KRS dan nilai yang telah diinput. | Jalankan setelah seluruh nilai kelas pada semester terkait selesai diinput. | `GetPerhitunganSKS` |
| **Aktivitas Mahasiswa & Kampus Merdeka** (`#/aktivitasmahasiswa`) | Mencatat aktivitas non-kelas reguler beserta dosen pembimbing/penguji, anggota kelompok mahasiswa, dan konversi pengakuan SKS / nilainya. | Kegiatan Kampus Merdeka wajib mengacu pada program kementerian yang valid. | `GetListAktivitasMahasiswa`, `InsertAktivitasMahasiswa`, `InsertKonversiKampusMerdeka` |
| **Konversi Aktivitas Mahasiswa** (`#/nilaiaktmhs`) | Memetakan aktivitas MBKM atau aktivitas mahasiswa ke mata kuliah pengakuan beserta nilai dan bobot SKS. | Aktivitas mahasiswa dan mata kuliah pengakuan harus tersedia sebelum konversi dilakukan. | `GetListKonversiKampusMerdeka`, `InsertKonversiKampusMerdeka`, `DeleteKonversiKampusMerdeka` |
| **Mahasiswa Lulus / Dropout** (`#/mahasiswalulusdo`) | Mendaftarkan mahasiswa yang telah menyelesaikan studi (SK Yudisium, Tanggal Kelulusan, Nomor Ijazah Nasional / PIN, IPK Akhir) atau mahasiswa keluar/DO. | Mahasiswa lulus wajib memiliki transkrip nilai lengkap dan total SKS memenuhi batas jenjang (cth: S1 minimal 144 SKS). | `GetListMahasiswaLulusDO`, `InsertMahasiswaLulusDO` |
| **Perhitungan Transkrip Angkatan** (`#/perhitungan_transkrip_angkatan`) | Mengkalkulasi transkrip kumulatif mahasiswa per angkatan untuk memastikan nilai terbaik yang diakui. | Jalankan kalkulasi sebelum mencetak transkrip akhir atau sebelum pelaporan yudisium kelulusan. | `HitungTranskripAngkatan`, `GetTranskripMahasiswa` |
| **Transkrip Mahasiswa** (`#/cek_transkrip_mahasiswa`) | Menampilkan riwayat nilai dan mata kuliah yang diakui dalam transkrip mahasiswa untuk pemeriksaan akhir. | Pastikan perhitungan transkrip angkatan telah dijalankan dan data nilai sudah lengkap. | `GetTranskripMahasiswa` |

### Pelengkap

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Skala Nilai** (`#/bobotnilai`) | Menentukan konversi nilai angka ke huruf (misal: 85-100 = A / 4.00) untuk masing-masing program studi dan semester berlaku. | Skala nilai harus didefinisikan sebelum penginputan nilai perkuliahan. | `GetListSkalaNilaiProdi`, `InsertSkalaNilaiProdi` |
| **Periode Perkuliahan** (`#/dayatampung`) | Mengisi tanggal mulai perkuliahan, tanggal selesai perkuliahan, serta daya tampung mahasiswa per program studi. | Diisi setiap awal semester baru. | `GetListPeriodePerkuliahan`, `InsertPeriodePerkuliahan` |
| **Semester** (`#/semester`) | Menampilkan daftar kode semester (contoh: 20241 = 2024 Ganjil, 20242 = 2024 Genap, 20243 = Pendek). | Data semester bersifat referensi standar nasional. | `GetSemester` |
| **Webservice** (`#/webservice`) | Menyediakan katalog lengkap fungsi WS, parameter request, contoh JSON, dan konsol pengujian interaktif. | Whitelist kosong mengizinkan semua IP; jika ada entri, hanya IP/domain aktif yang cocok yang diizinkan, selain akses internal server. Autentikasi tetap berlaku. Gunakan Sandbox untuk simulasi sebelum eksekusi ke Live. | `GetDictionary`, `GetToken` |
| **Panduan & Alur Input** (`#/panduan-feeder`) | Menjelaskan urutan input data, fungsi setiap menu, penggunaan Web Service, checkpoint, dan pembukaan periode lampau. | Gunakan sebagai acuan sebelum input, validasi, dan sinkronisasi data. | — |

### Rekapitulasi

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Rekap Pelaporan** (`#/rekapitulasi/rekap_pelaporan`) | Menampilkan ringkasan jumlah dan kesiapan data pelaporan pada semester aktif. | Pilih program studi dan semester yang sesuai sebelum membaca rekap. | `GetRekapLaporan` |
| **Jumlah Dosen** (`#/rekapitulasi/jumlah_dosen`) | Merekap jumlah dosen dan aktivitas penugasannya menurut program studi dan periode. | Pastikan penugasan dosen pada semester terkait sudah diperbarui. | `GetListDosen` |
| **Jumlah Mahasiswa** (`#/rekapitulasi/jumlah_mahasiswa`) | Merekap jumlah mahasiswa berdasarkan status, program studi, angkatan, dan periode pelaporan. | Gunakan filter yang sama saat membandingkan angka dengan laporan lain. | `GetListMahasiswa` |
| **Rekap IPS Mahasiswa** (`#/rekapitulasi/ips_mahasiswa`) | Menampilkan rekap IPS mahasiswa per semester untuk pemeriksaan hasil aktivitas kuliah. | Hitung aktivitas perkuliahan mahasiswa terlebih dahulu agar IPS sudah mutakhir. | `GetAktivitasKuliahMahasiswa` |
| **KRS Mahasiswa** (`#/rekapitulasi/krs_mahasiswa`) | Merekap mata kuliah yang diambil mahasiswa pada semester terpilih. | Pastikan peserta kelas dan periode semester sudah benar. | `GetPesertaKelasKuliah` |
| **KHS Mahasiswa** (`#/rekapitulasi/khs_mahasiswa`) | Merekap hasil studi dan nilai mahasiswa pada semester terpilih. | Pastikan nilai perkuliahan telah lengkap dan tersimpan. | `GetListNilaiPerkuliahanKelas` |
| **Laporan Status Mahasiswa** (`#/rekapitulasi/laporan_status_mahasiswa`) | Menampilkan status aktif, cuti, nonaktif, lulus, dan keluar untuk kebutuhan evaluasi pelaporan. | Periksa kesesuaian status dengan aktivitas kuliah mahasiswa. | `GetStatusMahasiswa` |
| **Laporan SKS Dosen Mengajar** (`#/rekapitulasi/laporan_sks_dosen_mengajar`) | Merekap beban SKS mengajar dosen dari kelas perkuliahan pada semester tertentu. | Penugasan dosen dan bobot SKS ajar pada kelas harus sudah lengkap. | `GetDosenPengajarKelasKuliah` |
| **Pelaporan Mahasiswa Per Checkpoint** (`#/rekapitulasi/checkpoint`) | Merekapitulasi data pelaporan mahasiswa masuk (Checkpoint I) dan mahasiswa keluar (Checkpoint II) per program studi dalam format ringkasan tabel PDDIKTI. | Pilih semester dan checkpoint (Checkpoint I atau Checkpoint II) yang ingin digenerate. | `GetRekapLaporan` |
| **Pelaporan Mahasiswa Per Checkpoint Detail** (`#/rekapitulasi/checkpointparam`) | Memeriksa detail kelengkapan status pelaporan mahasiswa masuk, mahasiswa keluar, dan aktivitas perkuliahan seluruh program studi secara terperinci sebelum sinkronisasi. | Pilih semester dan checkpoint untuk melihat rincian status data setiap program studi secara komprehensif. | `GetRekapLaporan` |
| **Grafik Pelaporan** (`#/grafikpelaporan`) | Menampilkan grafik dan tabel pelaporan per program studi dan periode perkuliahan, meliputi status AKM mahasiswa terdaftar, mahasiswa belum memiliki AKM, jumlah dosen, mahasiswa lulus/keluar, serta rekap AKM dan KRS. Grafik dapat diunduh dalam format PNG. | Pilih periode perkuliahan dan jenis grafik, lalu gunakan pencarian program studi bila diperlukan. Grafik menampilkan maksimal 20 program studi dengan jumlah terbesar; tabel memuat seluruh hasil pencarian. Bandingkan laporan menggunakan periode dan filter yang sama, serta periksa penanda AKM di luar populasi dan registrasi keluar tanpa periode. | — |

### Pengaturan

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Pengaturan Database** (`#/pengaturan/sandbox`) | Memilih database Live untuk pelaporan resmi atau Sandbox untuk simulasi dan pengujian. | Pastikan target database benar sebelum melakukan perubahan data. | — |
| **Pengaturan Periode** (`#/pengaturan/periode`) | Menetapkan semester aktif yang menjadi acuan filter dan transaksi aplikasi. | Ubah periode dengan hati-hati karena memengaruhi konteks data seluruh menu. | `GetSemester` |
| **Pengaturan Transkrip** (`#/pengaturan/transkrip`) | Mengatur ketentuan mata kuliah dan nilai yang digunakan dalam perhitungan transkrip. | Pastikan kebijakan transkrip sesuai ketentuan akademik perguruan tinggi. | — |
| **Validasi Feeder** (`#/pengaturan/validasifeeder/1`) | Memindai data lokal terhadap aturan validasi PDDIKTI dan menampilkan data yang perlu diperbaiki. | Perbaiki error validasi sebelum menjalankan sinkronisasi. | — |
| **Update Kode Registrasi** (`#/pengaturan/update_kode_registrasi`) | Memperbarui kode registrasi mahasiswa agar sesuai dengan identitas riwayat pendidikan. | Verifikasi mahasiswa sasaran dan hasil perubahan sebelum melanjutkan proses lain. | — |
| **Update Aplikasi** (`#/pengaturan/update_aplikasi`) | Memeriksa dan menjalankan pembaruan versi aplikasi Neo Feeder. | Pastikan koneksi, cadangan, dan layanan aplikasi siap sebelum pembaruan. | — |
| **Daftar Pengguna dan Hak Akses** (`#/pengaturan/pengguna`) | Menampilkan seluruh akun pengguna terdaftar, status keaktifan akun, unit organisasi/program studi, serta matriks hak akses Web UI dan Web Service (Live & Sandbox). | Gunakan fitur ini untuk memeriksa status hak akses akun pengguna dan menelusuri riwayat log aktivitas pengguna terkait. | `GetPengguna` ✗ |
| **Log Aplikasi** (`#/logfeeder`) | Menampilkan riwayat aktivitas perubahan database beserta pengguna, waktu, dan rincian data. | Gunakan filter untuk menelusuri aktivitas dan jangan mengubah data log secara manual. | — |

### Export Data

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Mahasiswa** (`#/export/mahasiswa`) | Mengekspor data mahasiswa untuk pemeriksaan atau pengolahan lanjutan. | Tentukan filter data sebelum mengunduh file. | — |
| **Nilai Transfer** (`#/export/nilaitf`) | Mengekspor nilai transfer mahasiswa beserta mata kuliah asal dan pengakuannya. | Pastikan data nilai transfer sudah lengkap. | — |
| **Penugasan Dosen** (`#/export/penugasandosen`) | Mengekspor daftar penugasan dosen pada periode pelaporan. | Pilih semester yang sesuai. | — |
| **Mata Kuliah** (`#/export/matakuliah`) | Mengekspor master mata kuliah program studi. | Gunakan filter program studi yang benar. | — |
| **Kelas Perkuliahan** (`#/export/kelasperkuliahan`) | Mengekspor kelas perkuliahan beserta informasi utamanya. | Pilih semester dan program studi sebelum ekspor. | — |
| **Kelas Perkuliahan Rencana Evaluasi** (`#/export/kelasperkuliahanrencanaevaluasi`) | Mengekspor komponen dan bobot rencana evaluasi setiap kelas. | Pastikan rencana evaluasi kelas sudah tersimpan. | — |
| **KRS Mahasiswa** (`#/export/krsmahasiswa`) | Mengekspor daftar peserta dan mata kuliah KRS mahasiswa. | Pilih semester pelaporan yang sesuai. | — |
| **Nilai Komponen Evaluasi** (`#/export/nilaikomponenevaluasi`) | Mengekspor nilai setiap komponen evaluasi kelas. | Pastikan komponen evaluasi dan nilainya sudah lengkap. | — |
| **Aktivitas Mengajar Dosen** (`#/export/aktmengajardosen`) | Mengekspor aktivitas dan beban mengajar dosen per kelas. | Periksa penugasan dosen dan SKS ajarnya. | — |
| **Aktivitas Kuliah** (`#/export/aktkuliah`) | Mengekspor aktivitas kuliah mahasiswa per semester. | Hitung dan periksa AKM sebelum ekspor. | — |
| **Mahasiswa Lulus / DO** (`#/export/mhslulusdo`) | Mengekspor data mahasiswa lulus, keluar, atau dropout. | Gunakan filter periode keluar yang benar. | — |
| **Transkrip** (`#/export/transkip`) | Mengekspor data transkrip nilai mahasiswa. | Jalankan perhitungan transkrip terlebih dahulu. | — |

### Sinkronisasi

| Menu (rute) | Fungsi utama | Prasyarat / aturan pengisian | WS terkait |
|---|---|---|---|
| **Sinkronisasi PDDIKTI** (`#/synchronize`) | Mengirim perubahan data lokal dan menarik pembaruan dari server PDDIKTI. | Gunakan database Live, selesaikan validasi, dan pastikan koneksi stabil. | — |
| **Sinkronisasi Pengguna** (`#/synchronize-pengguna`) | Menyelaraskan data pengguna yang berwenang mengakses aplikasi. | Jalankan hanya saat diperlukan dan periksa kembali hak akses pengguna. | — |
| **Sinkronisasi PDDIKTI Table** (`#/synchronize-table`) | Menjalankan sinkronisasi berdasarkan tabel data tertentu untuk penanganan terarah. | Pilih tabel dengan tepat dan hindari menjalankan mutasi yang tidak diperlukan. | — |
| **FAQ PDDIKTI** (`#/faq`) | Menampilkan daftar pertanyaan dan jawaban umum terkait penggunaan serta pelaporan PDDIKTI. | Gunakan pencarian sebelum menelusuri pertanyaan satu per satu. | — |

## Tab 4 — Tips & validasi checkpoint

PDDikti menilai pelaporan per semester pada dua checkpoint. Menu pemeriksanya:
**Pelaporan Mahasiswa Per Checkpoint** (`#/rekapitulasi/checkpoint`, ringkasan per prodi),
**…Per Checkpoint Detail** (`#/rekapitulasi/checkpointparam`, rincian status data), dan
**Grafik Pelaporan** (`#/grafikpelaporan`). WS-nya `GetRekapLaporan`.

### Checkpoint 1 — awal semester

**Batas waktu: maksimal 2 bulan sejak awal perkuliahan berjalan.** Fokus pada rencana studi
dan penerimaan (mahasiswa masuk).

1. Daya Tampung & Periode Perkuliahan aktif terisi.
2. Biodata & Riwayat Pendidikan mahasiswa baru terdaftar lengkap (NIK, nama ibu kandung valid).
3. Penugasan Dosen semester berjalan sudah ditetapkan.
4. Kelas Perkuliahan, Dosen Pengajar Kelas, dan KRS Peserta Kelas sudah terinput **100%**.
5. Aktivitas Kuliah Mahasiswa (AKM) dihitung — status aktif/cuti, IPS, IPK, SKS semester,
   SKS total.

### Checkpoint 2 — akhir semester

Dilaporkan setelah semester perkuliahan berakhir. Fokus pada hasil studi, aktivitas, dan
kelulusan (mahasiswa keluar).

1. Seluruh Nilai Perkuliahan Kelas (angka/huruf) terinput lengkap, **tanpa nilai kosong (K/T)**.
2. AKM diinput/diedit lalu **dihitung ulang setelah pengisian nilai**.
3. Aktivitas Mahasiswa (skripsi/tesis/magang/MBKM) dan konversi nilainya tercatat.
4. Mahasiswa lulus (dengan Nomor Ijazah Nasional / PIN) atau mahasiswa mutasi/DO dilaporkan.
5. Cek **Validasi Feeder** (`#/pengaturan/validasifeeder/1`) lalu **Sinkronisasi** hingga
   status 100%.

Rekap checkpoint memeriksa mahasiswa masuk (Checkpoint I) dan keluar (Checkpoint II) per prodi.
Grafik Pelaporan menandai dua anomali yang patut dicek: **AKM di luar populasi** dan
**registrasi keluar tanpa periode**. Bandingkan laporan hanya dengan periode & filter yang sama.

## Tab 5 — Ketentuan & klasifikasi perbaikan data

Perbaikan data pelaporan dikelompokkan menurut wewenang dan jenis datanya.

### A. Bisa diperbaiki sewaktu-waktu (tanpa pembukaan periode lampau)

Data master dan referensi kurikulum berikut boleh diubah/dilengkapi kapan saja di Neo Feeder:

- Skala Nilai (bobot nilai A, B, C, D, E per prodi)
- Mata Kuliah (MK)
- Substansi MK
- Kurikulum
- Kurikulum MK (pemetaan MK ke kurikulum)

### B. Hanya lewat portal PDDIKTI-Admin (tidak bisa di Feeder dengan tipe apa pun)

Diajukan melalui portal `pddikti-admin.kemdikbud.go.id`:

- Perubahan data mahasiswa **Lulus / Drop Out (DO)**
- **Input mahasiswa baru periode lampau** (didaftarkan di admin, lalu ditarik via klaim Tipe 3)
- Perubahan **NIM** & **data pokok mahasiswa** (nama, NIK, tempat/tanggal lahir, nama ibu kandung)

### C. Butuh Pembukaan Periode Lampau (persetujuan LLDIKTI/Pusat)

Semua transaksi semester yang sudah tutup. Menulis ke semester tutup tanpa pembukaan →
`error_code 116` (lihat `perilaku.md`). Tiga tipe:

| | **Tipe 1** — Perubahan & penghapusan histori mahasiswa | **Tipe 2** — Perubahan transaksi perkuliahan | **Tipe 3** — Klaim mahasiswa lampau |
|---|---|---|---|
| Untuk | Histori pendidikan mahasiswa (reguler & pindahan), nilai transfer, daya tampung, dan seluruh transaksi perkuliahan | Memperbaiki seluruh transaksi semester lampau (KRS, kelas, dosen ajar, nilai, AKM, aktivitas, daya tampung, nilai transfer) untuk mahasiswa yang **sudah terdaftar** | **Hanya** mengklaim mahasiswa baru periode lampau yang sudah diinput & disetujui di PDDIKTI-Admin |
| Batasan | NIM tidak bisa diubah (wajib PDDIKTI-Admin). Prodi & semester masuk tidak bisa diedit langsung | Tidak bisa menambah/mengklaim mahasiswa baru di semester lampau | Tidak membuka edit/hapus histori maupun transaksi lampau |
| Syarat dokumen | Surat permohonan resmi pimpinan PT, SPTJM bermaterai, Berita Acara Pemeriksaan (BAP) dari LLDIKTI | Surat permohonan resmi pimpinan PT dan SPTJM | Surat usulan resmi pimpinan PT, SPTJM bermaterai, bukti ijazah/transkrip asli, persetujuan/verifikasi LLDIKTI/Pusat |

**Prodi atau semester masuk salah** (kasus yang sering memancing developer membuat tombol
"Update riwayat pendidikan"): tidak bisa diedit langsung. Alurnya **hapus histori lewat Tipe 1
→ ajukan data pengganti di PDDIKTI-Admin → klaim data pengganti lewat Tipe 3**.

### Menu & aksi yang terbuka per tipe

| Menu & lokasi di Feeder | Aksi teknis & tombol yang terbuka | Tipe 1 | Tipe 2 | Tipe 3 |
|---|---|:-:|:-:|:-:|
| Daftar Mahasiswa > Tambah Histori Lampau | **Klaim mahasiswa lampau**: menarik mahasiswa baru periode lampau yang sudah diinput di PDDIKTI-Admin ke database lokal Feeder (WS: `KlaimMahasiswaLampau`, daftar: `GetListDaftarLampau`) | ✕ | ✕ | ✓ utama |
| Daftar Mahasiswa > Detail > Histori Pendidikan | **Edit/hapus histori pendidikan**: jalur masuk, pembiayaan awal, biaya masuk, peminatan, PT/prodi asal mahasiswa pindahan, atau hapus record histori. NIM, prodi & semester masuk terkunci di form ini | ✓ utama | ✕ | ✕ |
| Perkuliahan > Nilai Transfer / Konversi | Tambah mata kuliah konversi, edit, hapus nilai transfer mahasiswa pindahan/RPL pada semester yang dibuka | ✓ | ✓ | ✕ |
| Pelengkap > Periode Perkuliahan (Daya Tampung) | Input & edit daya tampung prodi per semester lampau yang dibuka | ✓ | ✓ | ✕ |
| Perkuliahan > Kelas Perkuliahan | Tambah/edit/hapus kelas, tambah/edit/hapus dosen pengajar kelas, komponen evaluasi kelas | ✓ | ✓ | ✕ |
| Perkuliahan > KRS Mahasiswa | Tambah peserta KRS, hapus peserta kelas, pengaturan KRS di semester lampau | ✓ | ✓ | ✕ |
| Perkuliahan > Nilai Perkuliahan | Input nilai angka/huruf per mahasiswa, bobot evaluasi nilai kelas, upload nilai | ✓ | ✓ | ✕ |
| Perkuliahan > AKM | Ubah status (aktif, cuti, non-aktif), isi pembiayaan, tombol **Hitung AKM** (IPS, IPK, SKS semester, SKS total) | ✓ | ✓ | ✕ |
| Perkuliahan > Aktivitas Mahasiswa & Konversi | Tambah/edit aktivitas, dosen pembimbing, dosen penguji, anggota, form konversi nilai aktivitas | ✓ | ✓ | ✕ |

### Alur teknis memakai open periode lampau

1. **Pengajuan & persetujuan** — PT mengajukan usulan pembukaan sesuai tipe di portal
   `pddikti-admin.kemdikbud.go.id` hingga berstatus **Disetujui**.
2. **Sinkronisasi awal** — jalankan menu **Sinkronisasi** di Neo Feeder. Ini mengunduh tabel
   `siak.perbaikanlaporansmt` yang berisi hak akses dan masa aktif periode terbuka (via WS
   terbaca dengan `GetPeriodeLampau`).
3. **Pilih alur sesuai tipe** — Tipe 1/2: pilih semester lampau lewat **Ganti Tahun Ajar /
   Semester**. Tipe 3: buka **Daftar Mahasiswa > Tambah Histori Lampau**.
4. **Lakukan aksi yang diizinkan** — Tipe 1 dan 2 memakai menu perbaikan pada tabel di atas.
   Tipe 3 hanya klaim mahasiswa lampau selama `tgl_selesai` belum lewat.
5. **Cek validasi & sinkronisasi akhir** — cek Validasi Feeder, lalu Sinkronisasi lagi agar
   data historis terkirim ke database PDDIKTI pusat.

Dampak ke SIAKAD: Push ke semester tutup harus dicegah sebelum memanggil Feeder (cek
`GetPeriode` dan `GetPeriodeLampau`), dan UI SIAKAD tidak boleh menawarkan edit NIM, data
pokok, prodi/semester masuk, atau data Lulus/DO yang sudah tersinkron — arahkan ke
PDDIKTI-Admin.

## Login, inisiasi & sinkronisasi (layar masuk)

- Login memakai akun role **PDDIKTI** (Admin PT, role 3) atau **PRODI** (Admin Prodi, role 6)
  pada `https://pddikti.kemdiktisaintek.go.id`, memilih **Tahun Ajaran**, dan captcha.
- Layar login punya tombol **Inisiasi Data** (penyiapan data awal instalasi) dan **Sync Data
  Pengguna** — yang terakhir hanya menurunkan data pengguna dari pusat.
- Sinkronisasi (`#/synchronize`) mengirim perubahan lokal dan menarik pembaruan pusat; wajib
  memakai database **Live**, validasi selesai, koneksi stabil. **Sinkronisasi PDDIKTI Table**
  (`#/synchronize-table`) untuk sinkron terarah per tabel.
- Data yang dibuat lewat WS berstatus `status_sync: belum sync` sampai sinkronisasi berhasil;
  beberapa validasi pusat (mis. Lulus/DO `1306`) baru lolos setelah itu.
