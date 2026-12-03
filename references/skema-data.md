# Skema data Neo Feeder

Semua tipe di bawah dibaca dari `GetDictionary` instalasi — itulah tipe kolom PostgreSQL
sesungguhnya di sisi Feeder. Kolom **tulis** (`record`) sering berbeda nama dari kolom **baca**
(mis. tulis `bobot_minimum` → baca `bobot_nilai_min`; tulis `sks_mata_kuliah` → baca `sks_mk`).
Jangan membandingkan nama kolom tulis dengan nama kolom baca secara langsung.

## Semantik ID

| ID | Dibuat oleh | Arti |
|---|---|---|
| `id_mahasiswa` | `InsertBiodataMahasiswa` | Orangnya, seumur hidup, lintas PT |
| `id_registrasi_mahasiswa` | `InsertRiwayatPendidikanMahasiswa` | Pendaftaran orang itu di satu prodi — dipakai hampir semua transaksi akademik |
| `id_dosen` | master dosen (tarik) | Orangnya |
| `id_registrasi_dosen` | `GetListPenugasanDosen` | Penugasan dosen di PT — dipakai mengajar/membimbing/menguji |
| `id_semester` | referensi | `YYYYT`, `T` = 1 ganjil / 2 genap / 3 pendek. `20261` = 2026/2027 Ganjil |
| `id_kurikulum`, `id_matkul`, `id_kelas_kuliah` | `Insert*` masing-masing | Selalu ambil dari respons, jangan pernah disusun sendiri |

## Peta relasi (dari `keterangan` GetDictionary)

Kolom di kiri hanya boleh diisi dengan ID yang berasal dari web service di kanan.

| Kolom | Diambil dari |
|---|---|
| `id_agama` | `GetAgama` |
| `id_aktivitas` | `GetListAktivitasMahasiswa` |
| `id_alat_transportasi` | `GetAlatTransportasi` |
| `id_anggota` | `GetListAnggotaAktivitasMahasiswa` |
| `id_bidang_minat` | `GetListBidangMinat` |
| `id_dosen` | `GetListDosen` |
| `id_fakultas` | `GetFakultas` |
| `id_jalur_daftar` | `GetJalurMasuk` |
| `id_jenis_daftar` | `GetJenisPendaftaran` |
| `id_jenis_evaluasi` | `GetJenisEvaluasi` |
| `id_jenis_keluar` | `GetJenisKeluar` |
| `id_jenis_prestasi` | `GetJenisPrestasi` |
| `id_jenis_substansi` | `GetJenisSubstansi` |
| `id_jenis_tinggal` | `GetJenisTinggal` |
| `id_kategori_kegiatan` | `GetKategoriKegiatan` |
| `id_kebutuhan_khusus_ayah` | `GetKebutuhanKhusus` |
| `id_kebutuhan_khusus_ibu` | `GetKebutuhanKhusus` |
| `id_kebutuhan_khusus_mahasiswa` | `GetKebutuhanKhusus` |
| `id_kelas_kuliah` | `GetListKelasKuliah`, `GetRiwayatNilaiMahasiswa` |
| `id_konversi_aktivitas` | `GetListKonversiKampusMerdeka` |
| `id_kurikulum` | `GetListKurikulum` |
| `id_mahasiswa` | `GetListMahasiswa` |
| `id_matkul` | `GetListMataKuliah`, `GetRiwayatNilaiMahasiswa` |
| `id_nilai_transfer` | `GetNilaiTransferPendidikanMahasiswa` |
| `id_pekerjaan_ayah` | `GetPekerjaan` |
| `id_pekerjaan_ibu` | `GetPekerjaan` |
| `id_pekerjaan_wali` | `GetPekerjaan` |
| `id_pembiayaan` | `GetPembiayaan` |
| `id_pendidikan_ayah` | `GetJenjangPendidikan` |
| `id_pendidikan_ibu` | `GetJenjangPendidikan` |
| `id_pendidikan_wali` | `GetJenjangPendidikan` |
| `id_penghasilan_ayah` | `GetPenghasilan` |
| `id_penghasilan_ibu` | `GetPenghasilan` |
| `id_penghasilan_wali` | `GetPenghasilan` |
| `id_perguruan_tinggi` | `GetAllPT`, `GetProfilPT` |
| `id_perguruan_tinggi_asal` | `GetAllPT` |
| `id_periode_keluar` | `GetListPeriodePerkuliahan` |
| `id_periode_masuk` | `GetSemester` |
| `id_prodi` | `GetProdi` |
| `id_prodi_asal` | `GetAllProdi`, `GetProdi` |
| `id_prodi_baru` | `GetProdi` |
| `id_registrasi_dosen` | `GetListPenugasanDosen` |
| `id_registrasi_mahasiswa` | `GetListRiwayatPendidikanMahasiswa` |
| `id_semester` | `GetSemester` |
| `id_status_mahasiswa` | `GetStatusMahasiswa` |
| `id_substansi` | `GetListSubstansiKuliah` |
| `id_tingkat_prestasi` | `GetTingkatPrestasi` |
| `id_wilayah` | `GetWilayah` |
| `kewarganegaraan` | `GetNegara` |
| `nama_perguruan_tinggi_asal` | `GetAllPT` |
| `nama_program_studi_asal` | `GetProdi` |

## Kolom per entitas

### Mata kuliah

Kunci: `id_matkul` · tulis: `InsertMataKuliah` · baca: `GetListMataKuliah`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `kode_mata_kuliah` | character varying(20) | **wajib** | Kode Matakuliah |
| `nama_mata_kuliah` | character varying(200) | opsional | Nama Matakuliah |
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `id_jenis_mata_kuliah` | character(1) | opsional | A=Wajib, B=Pilihan, C=Wajib Peminatan, D=Pilihan Peminatan, S=Tugas akhir/Skripsi/Tesis/Disertasi |
| `id_kelompok_mata_kuliah` | character(1) | opsional | A=MPK, B=MKK, C=MKB, D=MPB, E=MBB, F=MKU/MKDU, G=MKDK, H=MKK |
| `sks_tatap_muka` | numeric(5,2) | opsional | - |
| `sks_praktek` | numeric(5,2) | opsional | - |
| `sks_praktek_lapangan` | numeric(5,2) | opsional | - |
| `sks_simulasi` | numeric(5,2) | opsional | - |
| `metode_kuliah` | character varying(50) | opsional | - |
| `ada_sap` | numeric(1,0) | opsional | - |
| `ada_silabus` | numeric(1,0) | opsional | - |
| `ada_bahan_ajar` | numeric(1,0) | opsional | - |
| `ada_acara_praktek` | numeric(1,0) | opsional | - |
| `ada_diktat` | numeric(1,0) | opsional | - |
| `tanggal_mulai_efektif` | date | opsional | yyyy-mm-dd |
| `tanggal_akhir_efektif` | date | opsional | yyyy-mm-dd |

Kolom yang benar-benar dikembalikan `GetListMataKuliah` (hasil panggilan nyata): `id_jenj_didik`, `tgl_create`, `id_matkul`, `jns_mk`, `kel_mk`, `kode_mata_kuliah`, `nama_mata_kuliah`, `sks_mata_kuliah`, `id_prodi`, `nama_program_studi`, `id_jenis_mata_kuliah`, `id_kelompok_mata_kuliah`, `sks_tatap_muka`, `sks_praktek`, `sks_praktek_lapangan`, `sks_simulasi`, `metode_kuliah`, `ada_sap`, `ada_silabus`, `ada_bahan_ajar`, `ada_acara_praktek`, `ada_diktat`, `tanggal_mulai_efektif`, `tanggal_selesai_efektif`, `nama_kelompok_mata_kuliah`, `nama_jenis_mata_kuliah`, `status_sync`

> **Diterima lalu dibuang.** `ada_acara_praktek`, `ada_bahan_ajar`, `ada_diktat`, `ada_sap`, `ada_silabus` dikirim berisi, dibalas `error_code 0`, lalu terbaca `null`. Jangan dipakai sebagai dasar perbandingan Check.

> **Tidak bisa di-read-back dengan nama yang sama.** `tanggal_akhir_efektif` bisa ditulis tetapi tidak muncul pada `GetListMataKuliah`. Periksa apakah ada aksi `GetDetail*` yang mengembalikannya sebelum membandingkannya dalam Check.

### Substansi kuliah

Kunci: `id_substansi` · tulis: `InsertSubstansiKuliah` · baca: `GetListSubstansiKuliah`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `nama_substansi` | character varying(50) | **wajib** | - |
| `sks_mata_kuliah` | numeric(5,2) | opsional | - |
| `sks_tatap_muka` | numeric(5,2) | opsional | - |
| `sks_praktek` | numeric(5,2) | opsional | - |
| `sks_praktek_lapangan` | numeric(5,2) | opsional | - |
| `sks_simulasi` | numeric(5,2) | opsional | - |

### Kurikulum

Kunci: `id_kurikulum` · tulis: `InsertKurikulum` · baca: `GetListKurikulum`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `nama_kurikulum` | character varying(60) | **wajib** | - |
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `id_semester` | character(5) | **wajib** | ID Semester. Web Service: GetSemester |
| `jumlah_sks_lulus` | numeric(3,0) | **wajib** | - |
| `jumlah_sks_wajib` | numeric(3,0) | **wajib** | - |
| `jumlah_sks_pilihan` | numeric(3,0) | **wajib** | - |

Kolom yang benar-benar dikembalikan `GetListKurikulum` (hasil panggilan nyata): `id_jenj_didik`, `jml_sem_normal`, `id_kurikulum`, `nama_kurikulum`, `id_prodi`, `nama_program_studi`, `id_semester`, `semester_mulai_berlaku`, `jumlah_sks_lulus`, `jumlah_sks_wajib`, `jumlah_sks_pilihan`, `jumlah_sks_mata_kuliah_wajib`, `jumlah_sks_mata_kuliah_pilihan`, `status_sync`

### Mata kuliah dalam kurikulum

Kunci: `id_kurikulum + id_matkul` · tulis: `InsertMatkulKurikulum` · baca: `GetMatkulKurikulum`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_kurikulum` | uuid | **wajib** | ID Kurikulum SP. Web Service: GetListKurikulum |
| `id_matkul` | uuid | **wajib** | Web Service: GetListMataKuliah |
| `semester` | numeric(2,0) | **wajib** | semester matakuliah (1,2,3...8) |
| `sks_mata_kuliah` | numeric(5,2) | opsional | - |
| `sks_tatap_muka` | numeric(5,2) | opsional | - |
| `sks_praktek` | numeric(5,2) | opsional | - |
| `sks_praktek_lapangan` | numeric(5,2) | opsional | - |
| `sks_simulasi` | numeric(5,2) | opsional | - |
| `apakah_wajib` | numeric(1,0) | **wajib** | 1:Wajib, 0:Tidak Wajib |

Kolom yang benar-benar dikembalikan `GetMatkulKurikulum` (hasil panggilan nyata): `tgl_create`, `id_kurikulum`, `nama_kurikulum`, `id_matkul`, `kode_mata_kuliah`, `nama_mata_kuliah`, `id_prodi`, `nama_program_studi`, `semester`, `id_semester`, `semester_mulai_berlaku`, `sks_mata_kuliah`, `sks_tatap_muka`, `sks_praktek`, `sks_praktek_lapangan`, `sks_simulasi`, `apakah_wajib`, `status_sync`

### Rencana pembelajaran (RPS)

Kunci: `id_rencana_ajar` · tulis: `InsertRencanaPembelajaran` · baca: `GetListRencanaPembelajaran`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_matkul` | uuid | **wajib** | ID Mata Kuliah. Web Service: GetListMataKuliah |
| `pertemuan` | numeric(2,0) | opsional | - |
| `materi_indonesia` | character varying(1000) | opsional | - |
| `materi_inggris` | character varying(1000) | opsional | - |

Kolom yang benar-benar dikembalikan `GetListRencanaPembelajaran` (hasil panggilan nyata): `id_rencana_ajar`, `id_matkul`, `nama_mata_kuliah`, `kode_mata_kuliah`, `sks_mata_kuliah`, `id_prodi`, `nama_program_studi`, `pertemuan`, `materi_indonesia`, `materi_inggris`, `status_sync`

### Rencana evaluasi

Kunci: `id_rencana_evaluasi` · tulis: `InsertRencanaEvaluasi` · baca: `GetListRencanaEvaluasi`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_jenis_evaluasi` | numeric | **wajib** | ID Jenis Evaluasi. Web Service: GetJenisEvaluasi |
| `id_matkul` | uuid | **wajib** | ID Mata Kuliah. Web Service: GetListMataKuliah |
| `nama_evaluasi` | character varying(100) | opsional | - |
| `deskripsi_indonesia` | character varying(1000) | opsional | - |
| `deskripsi_inggris` | character varying(1000) | opsional | - |
| `nomor_urut` | numeric | opsional | - |
| `bobot_evaluasi` | numeric(3,2) | opsional | Min: 0, Max: 100 |

Kolom yang benar-benar dikembalikan `GetListRencanaEvaluasi` (hasil panggilan nyata): `id_jenis_evaluasi`, `id_rencana_evaluasi`, `jenis_evaluasi`, `id_matkul`, `nama_mata_kuliah`, `kode_mata_kuliah`, `sks_mata_kuliah`, `id_prodi`, `nama_program_studi`, `nama_evaluasi`, `deskripsi_indonesia`, `deskrips_inggris`, `nomor_urut`, `bobot_evaluasi`, `status_sync`

> **Tidak bisa di-read-back dengan nama yang sama.** `deskripsi_inggris` bisa ditulis tetapi tidak muncul pada `GetListRencanaEvaluasi`. Periksa apakah ada aksi `GetDetail*` yang mengembalikannya sebelum membandingkannya dalam Check.

### Kelas kuliah

Kunci: `id_kelas_kuliah` · tulis: `InsertKelasKuliah` · baca: `GetListKelasKuliah`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `id_semester` | character(5) | **wajib** | ID Semester. Web Service: GetSemester |
| `id_matkul` | uuid | **wajib** | Web Service: GetListMataKuliah |
| `nama_kelas_kuliah` | character varying(5) | **wajib** | - |
| `bahasan` | character varying(200) | opsional | - |
| `tanggal_mulai_efektif` | date | opsional | yyyy-mm-dd |
| `tanggal_akhir_efektif` | date | opsional | yyyy-mm-dd |
| `apa_untuk_pditt` | numeric(1,0) | opsional | - |
| `kapasitas` | numeric(5,0) | opsional | - |
| `lingkup` | numeric(1,0) | opsional | 1: Internal, 2: External, 3: Campuran |
| `mode` | character(1) | opsional | O: Online, F: Offline, M: Campuran |

Kolom yang benar-benar dikembalikan `GetListKelasKuliah` (hasil panggilan nyata): `id_kelas_kuliah`, `id_prodi`, `nama_program_studi`, `id_semester`, `nama_semester`, `id_matkul`, `kode_mata_kuliah`, `nama_mata_kuliah`, `nama_kelas_kuliah`, `sks`, `id_dosen`, `nama_dosen`, `jumlah_mahasiswa`, `apa_untuk_pditt`

> **Diterima lalu dibuang.** `kapasitas` dikirim berisi, dibalas `error_code 0`, lalu terbaca `null`. Jangan dipakai sebagai dasar perbandingan Check.

> **Tidak bisa di-read-back dengan nama yang sama.** `bahasan`, `lingkup`, `mode`, `tanggal_akhir_efektif`, `tanggal_mulai_efektif` bisa ditulis tetapi tidak muncul pada `GetListKelasKuliah`. Periksa apakah ada aksi `GetDetail*` yang mengembalikannya sebelum membandingkannya dalam Check.

### Dosen pengajar kelas

Kunci: `id_aktivitas_mengajar` · tulis: `InsertDosenPengajarKelasKuliah` · baca: `GetDosenPengajarKelasKuliah`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_registrasi_dosen` | uuid | **wajib** | ID Dosen. Web Service: GetListPenugasanDosen |
| `id_kelas_kuliah` | uuid | **wajib** | ID Kelas. Web Service: GetListKelasKuliah |
| `id_substansi` | uuid | opsional | ID Substansi Kuliah. Web Service: GetListSubstansiKuliah |
| `sks_substansi_total` | numeric(5,2) | **wajib** | - |
| `rencana_minggu_pertemuan` | numeric(2,0) | **wajib** | - |
| `realisasi_minggu_pertemuan` | numeric(2,0) | opsional | - |
| `id_jenis_evaluasi` | smallint(16,0) | **wajib** | Web Service: GetJenisEvaluasi |

Kolom yang benar-benar dikembalikan `GetDosenPengajarKelasKuliah` (hasil panggilan nyata): `id_aktivitas_mengajar`, `id_registrasi_dosen`, `id_dosen`, `nidn`, `nuptk`, `nama_dosen`, `id_kelas_kuliah`, `nama_kelas_kuliah`, `id_substansi`, `sks_substansi_total`, `rencana_minggu_pertemuan`, `realisasi_minggu_pertemuan`, `id_jenis_evaluasi`, `nama_jenis_evaluasi`, `id_prodi`, `id_semester`

### Peserta kelas (KRS)

Kunci: `id_kelas_kuliah + id_registrasi_mahasiswa` · tulis: `InsertPesertaKelasKuliah` · baca: `GetPesertaKelasKuliah`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_kelas_kuliah` | uuid | **wajib** | ID Kelas. Web Service: GetListKelasKuliah |
| `id_registrasi_mahasiswa` | uuid | **wajib** | Web Service: GetListRiwayatPendidikanMahasiswa |

Kolom yang benar-benar dikembalikan `GetPesertaKelasKuliah` (hasil panggilan nyata): `id_kelas_kuliah`, `nama_kelas_kuliah`, `id_registrasi_mahasiswa`, `id_mahasiswa`, `nim`, `nama_mahasiswa`, `id_matkul`, `kode_mata_kuliah`, `nama_mata_kuliah`, `id_prodi`, `nama_program_studi`, `angkatan`, `status_sync`

### Nilai perkuliahan kelas

Kunci: `id_kelas_kuliah + id_registrasi_mahasiswa` · tulis: `UpdateNilaiPerkuliahanKelas` · baca: `GetDetailNilaiPerkuliahanKelas`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `nilai_angka` | numeric(4,1) | opsional | - |
| `nilai_indeks` | numeric(4,2) | opsional | - |
| `nilai_huruf` | character(3) | opsional | - |

Kolom yang benar-benar dikembalikan `GetDetailNilaiPerkuliahanKelas` (hasil panggilan nyata): `id_prodi`, `nama_program_studi`, `id_semester`, `nama_semester`, `id_matkul`, `kode_mata_kuliah`, `nama_mata_kuliah`, `sks_mata_kuliah`, `id_kelas_kuliah`, `nama_kelas_kuliah`, `id_registrasi_mahasiswa`, `id_mahasiswa`, `nim`, `nama_mahasiswa`, `jurusan`, `angkatan`, `nilai_angka`, `nilai_indeks`, `nilai_huruf`

### Komponen evaluasi kelas

Kunci: `id_komponen_evaluasi` · tulis: `InsertKomponenEvaluasiKelas` · baca: `GetListKomponenEvaluasiKelas`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_kelas_kuliah` | - | opsional | - |
| `id_jenis_evaluasi` | numeric | **wajib** | ID Jenis Evaluasi. Web Service: GetJenisEvaluasi |
| `nama` | - | opsional | - |
| `nama_inggris` | - | opsional | - |
| `nomor_urut` | numeric | opsional | - |
| `bobot_evaluasi` | numeric(3,2) | opsional | Min: 0, Max: 100 |

Kolom yang benar-benar dikembalikan `GetListKomponenEvaluasiKelas` (hasil panggilan nyata): `id_komponen_evaluasi`, `id_kelas_kuliah`, `id_jenis_evaluasi`, `nama`, `nama_inggris`, `nomor_urut`, `bobot_evaluasi`, `last_update`, `tgl_create`

### Skala nilai prodi

Kunci: `id_bobot_nilai` · tulis: `InsertSkalaNilaiProdi` · baca: `GetListSkalaNilaiProdi`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `nilai_huruf` | character(3) | **wajib** | - |
| `nilai_indeks` | numeric(4,2) | opsional | - |
| `bobot_minimum` | numeric(5,2) | **wajib** | - |
| `bobot_maksimum` | numeric(5,2) | **wajib** | - |
| `tanggal_mulai_efektif` | date | **wajib** | yyyy-mm-dd |
| `tanggal_akhir_efektif` | date | **wajib** | yyyy-mm-dd |

Kolom yang benar-benar dikembalikan `GetListSkalaNilaiProdi` (hasil panggilan nyata): `nilai_indeks`, `tgl_create`, `id_bobot_nilai`, `id_prodi`, `nama_program_studi`, `nilai_huruf`, `bobot_nilai_min`, `bobot_nilai_maks`, `tanggal_mulai_efektif`, `tanggal_akhir_efektif`, `status_sync`

> **Tidak bisa di-read-back dengan nama yang sama.** `bobot_maksimum`, `bobot_minimum` bisa ditulis tetapi tidak muncul pada `GetListSkalaNilaiProdi`. Periksa apakah ada aksi `GetDetail*` yang mengembalikannya sebelum membandingkannya dalam Check.

### Biodata mahasiswa

Kunci: `id_mahasiswa` · tulis: `InsertBiodataMahasiswa` · baca: `GetBiodataMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `nama_mahasiswa` | character varying(100) | **wajib** | Nama Mahasiswa |
| `jenis_kelamin` | character(1) | **wajib** | L: Laki-laki, P: Perempuan, *: Belum ada informasi |
| `tempat_lahir` | character varying(32) | **wajib** | - |
| `tanggal_lahir` | date | **wajib** | yyyy-mm-dd |
| `id_agama` | smallint(16,0) | **wajib** | Web Service: GetAgama |
| `nik` | character(16) | **wajib** | Nomor Induk Kependudukan, wajib di isi |
| `nisn` | character(10) | opsional | Nomor Induk Siswa Nasional |
| `npwp` | character(15) | opsional | Nomor Pokok Wajib Pajak |
| `kewarganegaraan` | character(2) | **wajib** | Web Service: GetNegara |
| `jalan` | character varying(80) | opsional | Jalan |
| `dusun` | character varying(60) | opsional | Nama Dusun |
| `rt` | numeric(2,0) | opsional | - |
| `rw` | numeric(2,0) | opsional | - |
| `kelurahan` | character varying(60) | **wajib** | - |
| `kode_pos` | numeric(5,0) | opsional | - |
| `id_wilayah` | character(8) | **wajib** | ID Wilayah. Web Service: GetWilayah |
| `id_jenis_tinggal` | numeric(2,0) | opsional | Web Service: GetJenisTinggal |
| `id_alat_transportasi` | numeric(2,0) | opsional | Web Service: GetAlatTransportasi |
| `telepon` | character varying(20) | opsional | - |
| `handphone` | character varying(20) | opsional | - |
| `email` | character varying(60) | opsional | - |
| `penerima_kps` | numeric(1,0) | **wajib** | 0: Bukan penerima KPS, 1: Penerima KPS |
| `nomor_kps` | character varying(80) | opsional | Nomor KPS (KARTU PERLINDUNGAN SOSIAL) |
| `nik_ayah` | character(16) | opsional | Nomor Induk Kependudukan, wajib di isi |
| `nama_ayah` | character varying(100) | opsional | - |
| `tanggal_lahir_ayah` | date | opsional | yyyy-mm-dd |
| `id_pendidikan_ayah` | numeric(2,0) | opsional | Web Service: GetJenjangPendidikan |
| `id_pekerjaan_ayah` | integer(32,0) | opsional | Web Service: GetPekerjaan |
| `id_penghasilan_ayah` | integer(32,0) | opsional | Web Service: GetPenghasilan |
| `nik_ibu` | character(16) | opsional | Nomor Induk Kependudukan, wajib di isi |
| `nama_ibu_kandung` | character varying(100) | **wajib** | - |
| `tanggal_lahir_ibu` | date | opsional | yyyy-mm-dd |
| `id_pendidikan_ibu` | numeric(2,0) | opsional | Web Service: GetJenjangPendidikan |
| `id_pekerjaan_ibu` | integer(32,0) | opsional | Web Service: GetPekerjaan |
| `id_penghasilan_ibu` | integer(32,0) | opsional | Web Service: GetPenghasilan |
| `nama_wali` | character varying(100) | opsional | - |
| `tanggal_lahir_wali` | date | opsional | yyyy-mm-dd |
| `id_pendidikan_wali` | numeric(2,0) | opsional | Web Service: GetJenjangPendidikan |
| `id_pekerjaan_wali` | integer(32,0) | opsional | Web Service: GetPekerjaan |
| `id_penghasilan_wali` | integer(32,0) | opsional | Web Service: GetPenghasilan |
| `id_kebutuhan_khusus_mahasiswa` | integer(32,0) | **wajib** | Default 0. Web Service: GetKebutuhanKhusus |
| `id_kebutuhan_khusus_ayah` | integer(32,0) | **wajib** | Default 0. Web Service: GetKebutuhanKhusus |
| `id_kebutuhan_khusus_ibu` | integer(32,0) | **wajib** | Default 0. Web Service: GetKebutuhanKhusus |

Kolom yang benar-benar dikembalikan `GetBiodataMahasiswa` (hasil panggilan nyata): `nama_mahasiswa`, `jenis_kelamin`, `tempat_lahir`, `tanggal_lahir`, `id_mahasiswa`, `id_agama`, `nama_agama`, `nik`, `nisn`, `npwp`, `id_negara`, `kewarganegaraan`, `jalan`, `dusun`, `rt`, `rw`, `kelurahan`, `kode_pos`, `id_wilayah`, `nama_wilayah`, `id_jenis_tinggal`, `nama_jenis_tinggal`, `id_alat_transportasi`, `nama_alat_transportasi`, `telepon`, `handphone`, `email`, `penerima_kps`, `nomor_kps`, `nik_ayah`, `nama_ayah`, `tanggal_lahir_ayah`, `id_pendidikan_ayah`, `nama_pendidikan_ayah`, `id_pekerjaan_ayah`, `nama_pekerjaan_ayah`, `id_penghasilan_ayah`, `nama_penghasilan_ayah`, `nik_ibu`, `nama_ibu_kandung`, `tanggal_lahir_ibu`, `id_pendidikan_ibu`, `nama_pendidikan_ibu`, `id_pekerjaan_ibu`, `nama_pekerjaan_ibu`, `id_penghasilan_ibu`, `nama_penghasilan_ibu`, `nama_wali`, `tanggal_lahir_wali`, `id_pendidikan_wali`, `nama_pendidikan_wali`, `id_pekerjaan_wali`, `nama_pekerjaan_wali`, `id_penghasilan_wali`, `nama_penghasilan_wali`, `id_kebutuhan_khusus_mahasiswa`, `nama_kebutuhan_khusus_mahasiswa`, `id_kebutuhan_khusus_ayah`, `nama_kebutuhan_khusus_ayah`, `id_kebutuhan_khusus_ibu`, `nama_kebutuhan_khusus_ibu`, `status_sync`

### Riwayat pendidikan mahasiswa

Kunci: `id_registrasi_mahasiswa` · tulis: `InsertRiwayatPendidikanMahasiswa` · baca: `GetListRiwayatPendidikanMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_mahasiswa` | uuid | **wajib** | Web Service: GetListMahasiswa |
| `nim` | character varying(24) | **wajib** | NIM/NRP Mahasiswa |
| `id_jenis_daftar` | numeric(2,0) | **wajib** | Web Service: GetJenisPendaftaran |
| `id_jalur_daftar` | numeric(4,0) | opsional | Web Service: GetJalurMasuk |
| `id_periode_masuk` | character varying(5) | **wajib** | ID Mulai Semester. Web Service: GetSemester |
| `tanggal_daftar` | date | **wajib** | yyyy-mm-dd |
| `id_perguruan_tinggi` | uuid | **wajib** | ID Perguruan Tinggi. Web Service: GetProfilPT |
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `id_bidang_minat` | uuid | opsional | ID Bidang Minat. Web Service: GetListBidangMinat |
| `sks_diakui` | numeric(3,0) | opsional | - |
| `id_perguruan_tinggi_asal` | uuid | opsional | ID Perguruan Tinggi. Web Service: GetAllPT |
| `id_prodi_asal` | uuid | opsional | ID Prodi. Web Service: GetAllProdi |
| `id_pembiayaan` | uuid | opsional | ID Pembiayaan Awal. Web Service: GetPembiayaan |
| `biaya_masuk` | numeric(16,2) | **wajib** | Total biaya masuk kuliah mahasiswa |

Kolom yang benar-benar dikembalikan `GetListRiwayatPendidikanMahasiswa` (hasil panggilan nyata): `id_registrasi_mahasiswa`, `id_mahasiswa`, `nim`, `nama_mahasiswa`, `id_jenis_daftar`, `nama_jenis_daftar`, `id_jalur_daftar`, `id_periode_masuk`, `nama_periode_masuk`, `id_jenis_keluar`, `keterangan_keluar`, `id_perguruan_tinggi`, `nama_perguruan_tinggi`, `id_prodi`, `nama_program_studi`, `sks_diakui`, `id_perguruan_tinggi_asal`, `nama_perguruan_tinggi_asal`, `id_prodi_asal`, `nama_program_studi_asal`, `jenis_kelamin`, `tanggal_daftar`, `nama_ibu_kandung`, `id_pembiayaan`, `nama_pembiayaan_awal`, `biaya_masuk`, `id_bidang_minat`, `nm_bidang_minat`, `id_periode_keluar`, `tanggal_keluar`, `last_update`, `tgl_create`, `status_sync`

### AKM (perkuliahan mahasiswa)

Kunci: `id_registrasi_mahasiswa + id_semester` · tulis: `InsertPerkuliahanMahasiswa` · baca: `GetListPerkuliahanMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_registrasi_mahasiswa` | uuid | **wajib** | ID Registrasi Mahasiswa. Web Service: GetListRiwayatPendidikanMahasiswa |
| `id_semester` | character(5) | **wajib** | ID Semester. Web Service: GetSemester |
| `id_status_mahasiswa` | character(1) | **wajib** | ID Status Mahasiswa. Web Service: GetStatusMahasiswa |
| `ips` | double precision | opsional | Indeks Prestasi Semester |
| `ipk` | double precision | opsional | Indeks Prestasi Kumulatif |
| `sks_semester` | numeric(3,0) | opsional | Total SKS yang diambil mahasiswa pada semester ini |
| `total_sks` | numeric(3,0) | opsional | Total SKS yang diambil mahasiswa sejak awal masuk |
| `biaya_kuliah_smt` | numeric(16,2) | **wajib** | Total biaya kuliah mahasiswa pada semester ini |
| `id_pembiayaan` | - | **wajib** | Jenis Pembiayaan Mahasiswa |

Kolom yang benar-benar dikembalikan `GetListPerkuliahanMahasiswa` (hasil panggilan nyata): `id_registrasi_mahasiswa`, `nim`, `nama_mahasiswa`, `id_prodi`, `nama_program_studi`, `angkatan`, `id_periode_masuk`, `id_semester`, `nama_semester`, `id_status_mahasiswa`, `nama_status_mahasiswa`, `ips`, `ipk`, `sks_semester`, `sks_total`, `biaya_kuliah_smt`, `id_pembiayaan`, `status_sync`

> **Tidak bisa di-read-back dengan nama yang sama.** `total_sks` bisa ditulis tetapi tidak muncul pada `GetListPerkuliahanMahasiswa`. Periksa apakah ada aksi `GetDetail*` yang mengembalikannya sebelum membandingkannya dalam Check.

### Periode perkuliahan

Kunci: `id_prodi + id_semester` · tulis: `InsertPeriodePerkuliahan` · baca: `GetListPeriodePerkuliahan`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_prodi` | uuid | **wajib** | ID Prodi. Web Service: GetProdi |
| `id_semester` | character(5) | **wajib** | ID Semester. Web Service: GetSemester |
| `jumlah_target_mahasiswa_baru` | numeric(6,0) | opsional | - |
| `jumlah_pendaftar_ikut_seleksi` | numeric(6,0) | opsional | - |
| `jumlah_pendaftar_lulus_seleksi` | numeric(6,0) | opsional | - |
| `jumlah_daftar_ulang` | numeric(6,0) | opsional | - |
| `jumlah_mengundurkan_diri` | numeric(5,0) | opsional | - |
| `jumlah_minggu_pertemuan` | numeric(2,0) | opsional | - |
| `tanggal_awal_perkuliahan` | date | **wajib** | yyyy-mm-dd |
| `tanggal_akhir_perkuliahan` | date | **wajib** | yyyy-mm-dd |

Kolom yang benar-benar dikembalikan `GetListPeriodePerkuliahan` (hasil panggilan nyata): `id_prodi`, `nama_program_studi`, `id_semester`, `nama_semester`, `jumlah_target_mahasiswa_baru`, `tanggal_awal_perkuliahan`, `tanggal_akhir_perkuliahan`, `calon_ikut_seleksi`, `calon_lulus_seleksi`, `daftar_sbg_mhs`, `pst_undur_diri`, `jml_mgu_kul`, `metode_kul`, `metode_kul_eks`, `tgl_create`, `last_update`, `status_sync`

> **Tidak bisa di-read-back dengan nama yang sama.** `jumlah_daftar_ulang`, `jumlah_mengundurkan_diri`, `jumlah_minggu_pertemuan`, `jumlah_pendaftar_ikut_seleksi`, `jumlah_pendaftar_lulus_seleksi` bisa ditulis tetapi tidak muncul pada `GetListPeriodePerkuliahan`. Periksa apakah ada aksi `GetDetail*` yang mengembalikannya sebelum membandingkannya dalam Check.

### Aktivitas mahasiswa

Kunci: `id_aktivitas` · tulis: `InsertAktivitasMahasiswa` · baca: `GetListAktivitasMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `program_mbkm` | numeric | **wajib** | 0: Mandiri, 1: Flagship |
| `jenis_anggota` | numeric | **wajib** | 0: Personal, 1: Kelompok |
| `id_jenis_aktivitas` | numeric | **wajib** | ID Jenis Aktivitas. Web Service : GetJenisAktivitasMahasiswa |
| `id_prodi` | uuid | **wajib** | ID SMS (Satuan Manajemen Sumberdaya). Web Service: GetProdi |
| `id_semester` | character | **wajib** | ID Semester. Web Service: GetSemester |
| `judul` | character varying | **wajib** | - |
| `keterangan` | text | opsional | - |
| `lokasi` | character varying | opsional | - |
| `sk_tugas` | character varying | opsional | - |
| `tanggal_sk_tugas` | date | opsional | - |
| `tanggal_mulai` | date | opsional | - |
| `tanggal_selesai` | date | opsional | - |

### Anggota aktivitas

Kunci: `id_anggota` · tulis: `InsertAnggotaAktivitasMahasiswa` · baca: `GetListAnggotaAktivitasMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_aktivitas` | uuid | **wajib** | Web Service: GetListAktivitasMahasiswa |
| `id_registrasi_mahasiswa` | uuid | **wajib** | Web Service: GetListRiwayatPendidikanMahasiswa |
| `jenis_peran` | character | **wajib** | 1: Ketua, 2: Anggota, 3: Personal |

### Dosen pembimbing aktivitas

Kunci: `id_bimbing_mahasiswa` · tulis: `InsertBimbingMahasiswa` · baca: `GetListBimbingMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_aktivitas` | uuid | **wajib** | Web Service: GetListAktivitasMahasiswa |
| `id_kategori_kegiatan` | integer | **wajib** | Web Service: GetKategoriKegiatan |
| `id_dosen` | uuid | **wajib** | ID Dosen. Web Service: GetListDosen |
| `pembimbing_ke` | numeric | **wajib** | - |

### Dosen penguji aktivitas

Kunci: `id_uji` · tulis: `InsertUjiMahasiswa` · baca: `GetListUjiMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_aktivitas` | uuid | **wajib** | Web Service: GetListAktivitasMahasiswa |
| `id_kategori_kegiatan` | integer | **wajib** | Web Service: GetKategoriKegiatan |
| `id_dosen` | uuid | **wajib** | ID Dosen. Web Service: GetListDosen |
| `penguji_ke` | numeric | **wajib** | - |

### Konversi Kampus Merdeka

Kunci: `id_konversi_aktivitas` · tulis: `InsertKonversiKampusMerdeka` · baca: `GetListKonversiKampusMerdeka`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_semester` | - | opsional | - |
| `id_matkul` | uuid | **wajib** | ID Mata Kuliah. Web Service: GetListMataKuliah |
| `id_anggota` | uuid | **wajib** | ID Anggota Aktivitas Mahasiswa. Web Service: GetListAnggotaAktivitasMahasiswa |
| `id_aktivitas` | uuid | **wajib** | ID Aktivitas Mahasiswa. Web Service: GetListAktivitasMahasiswa |
| `sks_mata_kuliah` | numeric(5,0) | **wajib** | - |
| `nilai_angka` | numeric | **wajib** | - |
| `nilai_indeks` | numeric | **wajib** | - |
| `nilai_huruf` | character(3) | **wajib** | - |

### Prestasi mahasiswa

Kunci: `id_prestasi` · tulis: `InsertPrestasiMahasiswa` · baca: `GetListPrestasiMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_mahasiswa` | uuid | **wajib** | ID Mahasiswa. Web Service: GetListMahasiswa |
| `id_jenis_prestasi` | integer | **wajib** | ID Jenis Prestasi. Web Service: GetJenisPrestasi |
| `id_tingkat_prestasi` | integer | **wajib** | ID Tingkat Prestasi. Web Service: GetTingkatPrestasi |
| `nama_prestasi` | character varying | **wajib** | - |
| `tahun_prestasi` | numeric | **wajib** | - |
| `penyelenggara` | character varying | opsional | - |
| `peringkat` | integer | opsional | - |
| `id_aktivitas` | uuid | opsional | ID Aktivitas Mahasiswa. Web Service: GetListAktivitasMahasiswa |

### Nilai transfer

Kunci: `id_transfer` · tulis: `InsertNilaiTransferPendidikanMahasiswa` · baca: `GetNilaiTransferPendidikanMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_semester` | - | **wajib** | - |
| `id_aktivitas` | uuid | opsional | Web Service: GetListAktivitasMahasiswa |
| `id_registrasi_mahasiswa` | uuid | **wajib** | Web Service: GetListRiwayatPendidikanMahasiswa |
| `kode_mata_kuliah_asal` | character varying(20) | **wajib** | - |
| `nama_mata_kuliah_asal` | character varying(200) | **wajib** | Nama Matakuliah |
| `sks_mata_kuliah_asal` | numeric(2,0) | **wajib** | - |
| `nilai_huruf_asal` | character varying(3) | **wajib** | - |
| `id_matkul` | uuid | **wajib** | Web Service: GetListMataKuliah |
| `sks_mata_kuliah_diakui` | numeric(2,0) | **wajib** | - |
| `nilai_huruf_diakui` | character varying(3) | **wajib** | - |
| `nilai_angka_diakui` | numeric(5,2) | **wajib** | - |
| `id_perguruan_tinggi` | uuid | opsional | - |

### Transkrip

Kunci: `—` · tulis: `InsertTranskripMahasiswa` · baca: `GetTranskripMahasiswa`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_registrasi_mahasiswa` | uuid | **wajib** | ID Registrasi Mahasiswa. Web Service: GetListRiwayatPendidikanMahasiswa |
| `id_matkul` | uuid | **wajib** | ID Mata Kuliah yang diambil mahasiswa. Web Service: GetRiwayatNilaiMahasiswa |
| `id_kelas_kuliah` | uuid | **wajib** | ID Kelas Perkuliahan yang diambil mahasiswa. Jika data transkrip yang ingin dimasukkan berasal dari nilai kelas perkuliahan, maka hapus parameter id_nilai_transfer & id_konversi_aktivitas. Web Service: GetRiwayatNilaiMahasiswa |
| `id_nilai_transfer` | uuid | **wajib** | ID Nilai Transfer mahasiswa. Jika data transkrip yang ingin dimasukkan berasal dari nilai transfer, maka hapus parameter id_kelas_kuliah & id_konversi_aktivitas. Web Service: GetNilaiTransferPendidikanMahasiswa |
| `id_konversi_aktivitas` | uuid | **wajib** | ID Nilai Konversi Aktivitas Kampus Merdeka. Jika data transkrip yang ingin dimasukkan berasal dari nilai konversi kampus merdeka, maka hapus parameter id_kelas_kuliah & id_nilai_transfer. Web Service: GetListKonversiKampusMerdeka |
| `smt_diambil` | numeric(2) | **wajib** | Semester diambilnya nilai kelas perkuliahan / nilai transfer |

### Mahasiswa lulus / DO

Kunci: `id_registrasi_mahasiswa` · tulis: `InsertMahasiswaLulusDO` · baca: `GetListMahasiswaLulusDO`

| Kolom (tulis) | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `id_registrasi_mahasiswa` | uuid | **wajib** | Web Service: GetListRiwayatPendidikanMahasiswa |
| `id_jenis_keluar` | character(1) | **wajib** | Web Service: GetJenisKeluar |
| `tanggal_keluar` | date | **wajib** | yyyy-mm-dd |
| `id_periode_keluar` | numeric(5, 0) | **wajib** | Web Service: GetListPeriodePerkuliahan |
| `keterangan` | character varying(128) | opsional | Keterangan |
| `nomor_sk_yudisium` | character varying(80) | opsional | - |
| `tanggal_sk_yudisium` | date | opsional | yyyy-mm-dd |
| `ipk` | double precision | opsional | - |
| `nomor_ijazah` | character varying(80) | opsional | - |
| `jalur_skripsi` | numeric(1,0) | opsional | - |
| `judul_skripsi` | character varying(500) | opsional | - |
| `bulan_awal_bimbingan` | date | opsional | yyyy-mm-dd |
| `bulan_akhir_bimbingan` | date | opsional | yyyy-mm-dd |
