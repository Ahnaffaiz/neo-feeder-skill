# Katalog Web Service Neo Feeder 4.x — indeks 247 aksi

Sumber: katalog halaman **Webservice** (`#/webservice`, tab "Katalog Fungsi") Neo Feeder
v4.0.0 (database 3.55). Data mentah: `assets/ws-catalog-v4.0.0.json`. Rincian per aksi
(parameter, contoh request, contoh respons, catatan) ada di `katalog-ws-v4/<kategori>.md` —
cari dengan `grep -n '## \`NamaAksi\`' references/katalog-ws-v4/*.md`.

UI menampilkan **241** fungsi; 6 fungsi kategori `GENERIC` ada di data katalog tetapi disaring
dari tampilan. Ringkasan kategori di halaman Panduan memakai hitungan yang sama.

**🆕** = tidak termasuk 223 aksi yang terverifikasi pada instalasi 3.1 (`aksi.md`). Aksi ini
belum pernah dipanggil untuk verifikasi skill ini: pastikan dulu dengan
`python3 scripts/feeder.py exists <Aksi>` di instalasi yang dihadapi. Khusus keluarga
`*MBKMFlagship`: tercantum di katalog v4 tetapi **tidak ada** di instalasi 3.1 yang diuji
(memanggilnya di sana menggantung).

Kebalikannya, tiga nama yang pernah muncul di kode integrasi — `GetListProdi`,
`GetListSemester`, `GetStatusSinkronisasi` — tidak ada di katalog v4 maupun instalasi 3.1. Pakai
`GetProdi`/`GetAllProdi` dan `GetSemester`.

## Kualitas katalog — baca sebelum menyalin contoh

Katalog ditulis pembuat UI, bukan direkam dari panggilan nyata:

- **116 dari 247 contoh respons adalah placeholder** (`{"id":"uuid-1","nama":"Contoh Data"}`).
  Bentuk respons yang benar ada di `skema-data.md` dan contoh nyata koleksi Postman.
- Kunci ID di contoh respons `Insert*` dikarang dari nama tabel (`id_biodatamahasiswa`,
  `id_kelaskuliah`, `id_perkuliahanmahasiswa`, …). Respons nyata (terekam di koleksi Postman):
  `InsertKelasKuliah` → `{"id_kelas_kuliah": …}`, `InsertRencanaPembelajaran` →
  `{"id_rencana_ajar": …}`, `InsertPerkuliahanMahasiswa` → kunci komposit
  `{"id_registrasi_mahasiswa": …, "id_semester": …}`. Baca kunci dari respons nyata, jangan
  di-*hardcode* dari katalog.
- Nilai contoh melanggar aturan validasi: tanggal bergaris miring (`2021/07/03`, padahal wajib
  `yyyy-mm-dd`), `nilai_angka: "90,2"` (koma desimal), `ipk: "33.47"`, NIK berulang
  (`1111111111111111`, ditolak `error_code 196`), `nisn: "123"`. Jangan dipakai sebagai data uji.
- Tabel parameter sebagian besar aksi tulis hanya berisi `token` dan `record`. Daftar kolom
  `record` yang benar (nama, tipe, wajib) ada di `skema-data.md` atau `feeder.py dict <Aksi>`.
- Kunci `key` di contoh tidak selalu konsisten dengan respons Insert-nya (mis. Rencana
  Pembelajaran: respons `id_rencanapembelajaran`, Update/Delete memakai `id_rencana_ajar`).
  Yang dipakai `key` adalah nama kolom kunci entitas.

## Aksi 🆕 yang perlu diketahui

| Aksi | Kegunaan |
|---|---|
| `GetMonitoringAkademikSummary` | Ringkasan per semester: jumlah mahasiswa masa studi **habis**, **kritis**, **waspada**, dan **belum_akm**. `filter` berupa **objek** `{"id_smt":"20252"}` (bukan string SQL). Hasil di-cache server (`cached`, `refreshing`, `generated_at`). |
| `GetMonitoringAkademikList` | Daftar mahasiswa satu kategori monitoring. `filter` objek `{id_smt, kategori, pencarian}`; `kategori` = `habis`/`kritis`/`waspada`/`belum_akm` (default `habis`); `limit` default 10 **maks 100**; respons punya `meta.total`. Kolom: `id_reg_pd`, `id_pd`, `nim`, `nm_pd`, `prodi`, `mulai_smt`. |
| `ResyncMahasiswaLulusDO` | Menandai baris Lulus/DO yang sudah tersinkron agar **dikirim ulang** pada sinkronisasi berikutnya. `key: {id_registrasi_mahasiswa}`. |
| `RestoreBiodataMahasiswa`, `RestoreRiwayatPendidikanMahasiswa`, `RestorePrestasiMahasiswa`, `RestoreAjarDosen` | Memulihkan data yang terhapus (pasangan `GetDataTerhapus`). Bentuk: `{act, token, key:{<kolom kunci>}}` — `{id_mahasiswa}` untuk biodata, `{id_registrasi_mahasiswa}` untuk riwayat pendidikan. Contoh katalog tidak lengkap: `RestoreRiwayatPendidikanMahasiswa` tanpa `act`, `RestorePrestasiMahasiswa` dan `RestoreAjarDosen` tanpa `key`; kunci keduanya belum diketahui — periksa `feeder.py dict <Aksi>`. |
| `KlaimMahasiswaLampau` | Versi WS dari "Tambah Histori Lampau" (pembukaan periode lampau **Tipe 3**). `record: {nim, nik}`. Daftar kandidat: `GetListDaftarLampau`. |
| `InsertAnggotaAktivitasKampusMahasiswa`, `UpdateAnggotaAktivitasKampusMahasiswa`, `DeleteAnggotaAktivitasKampusMerdeka` | Anggota aktivitas Kampus Merdeka. `record: {id_aktivitas, id_registrasi_mahasiswa, jenis_peran}`. |
| `GetListAktivitasMBKMFlagship`, `InsertAktivitasMBKMFlagship` | Aktivitas MBKM Flagship (tidak ada di instalasi 3.1 yang diuji). |
| `GetMataKuliah`, `GetSubstansi`, `GetCountSubstansi`, `GetDetailBiodataDosen`, `ExportDataPenugasanDosen` | Varian baca tambahan. |
| `GetRecord`, `GetRecordset`, `GetCountRecordset`, `InsertRecord`, `UpdateRecord`, `DeleteRecord` | **Generic CRUD langsung ke tabel** (parameter `table`). Lihat peringatan di `panduan-webservice.md`. |

## Indeks lengkap per kategori

### Autentikasi & Sistem — 4 fungsi (`katalog-ws-v4/auth.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `GetAllPT` | Referensi | Mengambil data All P T. |
| `GetDictionary` | Lainnya | Mengambil data Dictionary. |
| `GetProfilPT` | Referensi | Mengambil data Profil P T. |
| `GetToken` | Lainnya | Mengambil data Token. |

### Mahasiswa — 87 fungsi (`katalog-ws-v4/mhs.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteAktivitasMahasiswa` | Mahasiswa | Menghapus data Aktivitas Mahasiswa. |
| `DeleteAnggotaAktivitasMahasiswa` | Mahasiswa | Menghapus data Anggota Aktivitas Mahasiswa. |
| `DeleteBimbingMahasiswa` | Mahasiswa | Menghapus data Bimbing Mahasiswa. |
| `DeleteBiodataMahasiswa` | Mahasiswa | Menghapus data Biodata Mahasiswa. |
| `DeleteMahasiswaLulusDO` | Mahasiswa | Menghapus data Mahasiswa Lulus D O. |
| `DeleteNilaiTransferPendidikanMahasiswa` | Mahasiswa | Menghapus data Nilai Transfer Pendidikan Mahasiswa. |
| `DeletePerkuliahanMahasiswa` | Mahasiswa | Menghapus data Perkuliahan Mahasiswa. |
| `DeletePrestasiMahasiswa` | Mahasiswa | Menghapus data Prestasi Mahasiswa. |
| `DeleteRiwayatPendidikanMahasiswa` | Mahasiswa | Menghapus data Riwayat Pendidikan Mahasiswa. |
| `DeleteTranskripMahasiswa` | Mahasiswa | Menghapus data Transkrip Mahasiswa. |
| `DeleteUjiMahasiswa` | Mahasiswa | Menghapus data Uji Mahasiswa. |
| `DetailBiodataDosen` | Dosen | Mendapatkan rincian/detail data Biodata Dosen. |
| `ExportDataMahasiswa` | Export Data | Mengekspor rekapitulasi data Data Mahasiswa. |
| `ExportDataMahasiswaKRS` | Export Data | Mengekspor rekapitulasi data Data Mahasiswa K R S. |
| `ExportDataMahasiswaLulus` | Export Data | Mengekspor rekapitulasi data Data Mahasiswa Lulus. |
| `ExportDataNilaiTransfer` | Export Data | Mengekspor rekapitulasi data Data Nilai Transfer. |
| `GetAktivitasKuliahMahasiswa` | Mahasiswa | Mengambil data Aktivitas Kuliah Mahasiswa. |
| `GetBiodataMahasiswa` | Mahasiswa | Mengambil data Biodata Mahasiswa. |
| `GetCountAktivitasMahasiswa` | Mahasiswa | Menghitung total baris data Aktivitas Mahasiswa sesuai kriteria filter. |
| `GetCountBiodataMahasiswa` | Mahasiswa | Menghitung total baris data Biodata Mahasiswa sesuai kriteria filter. |
| `GetCountMahasiswa` | Mahasiswa | Menghitung total baris data Mahasiswa sesuai kriteria filter. |
| `GetCountMahasiswaBimbinganDosen` | Mahasiswa | Menghitung total baris data Mahasiswa Bimbingan Dosen sesuai kriteria filter. |
| `GetCountMahasiswaLulusDO` | Mahasiswa | Menghitung total baris data Mahasiswa Lulus D O sesuai kriteria filter. |
| `GetCountNilaiTransferPendidikanMahasiswa` | Mahasiswa | Menghitung total baris data Nilai Transfer Pendidikan Mahasiswa sesuai kriteria filter. |
| `GetCountPerkuliahanMahasiswa` | Kelas Kuliah | Menghitung total baris data Perkuliahan Mahasiswa sesuai kriteria filter. |
| `GetCountPrestasiMahasiswa` | Mahasiswa | Menghitung total baris data Prestasi Mahasiswa sesuai kriteria filter. |
| `GetCountRiwayatNilaiMahasiswa` | Mahasiswa | Menghitung total baris data Riwayat Nilai Mahasiswa sesuai kriteria filter. |
| `GetCountRiwayatPendidikanMahasiswa` | Mahasiswa | Menghitung total baris data Riwayat Pendidikan Mahasiswa sesuai kriteria filter. |
| `GetDataLengkapMahasiswaProdi` | Mahasiswa | Mengambil data Data Lengkap Mahasiswa Prodi. |
| `GetDetailMahasiswaLulusDO` | Mahasiswa | Mendapatkan rincian/detail data Mahasiswa Lulus D O. |
| `GetDetailPerkuliahanMahasiswa` | Kelas Kuliah | Mendapatkan rincian/detail data Perkuliahan Mahasiswa. |
| `GetJenisAktivitasMahasiswa` | Mahasiswa | Mengambil data Jenis Aktivitas Mahasiswa. |
| `GetKRSMahasiswa` | Mahasiswa | Mengambil data K R S Mahasiswa. |
| `GetListAktivitasMBKMFlagship` 🆕 | Mahasiswa | Mendapatkan daftar data Aktivitas M B K M Flagship dengan filter, limit, dan offset. |
| `GetListAktivitasMahasiswa` | Mahasiswa | Mendapatkan daftar data Aktivitas Mahasiswa dengan filter, limit, dan offset. |
| `GetListAnggotaAktivitasMahasiswa` | Mahasiswa | Mendapatkan daftar data Anggota Aktivitas Mahasiswa dengan filter, limit, dan offset. |
| `GetListBimbingMahasiswa` | Mahasiswa | Mendapatkan daftar data Bimbing Mahasiswa dengan filter, limit, dan offset. |
| `GetListMahasiswa` | Mahasiswa | Mendapatkan daftar data Mahasiswa dengan filter, limit, dan offset. |
| `GetListMahasiswaLulusDO` | Mahasiswa | Mendapatkan daftar data Mahasiswa Lulus D O dengan filter, limit, dan offset. |
| `GetListPerkuliahanMahasiswa` | Kelas Kuliah | Mendapatkan daftar data Perkuliahan Mahasiswa dengan filter, limit, dan offset. |
| `GetListPerubahanRiwayatPendidikan` | Mahasiswa | Mendapatkan daftar data Perubahan Riwayat Pendidikan dengan filter, limit, dan offset. |
| `GetListPrestasiMahasiswa` | Mahasiswa | Mendapatkan daftar data Prestasi Mahasiswa dengan filter, limit, dan offset. |
| `GetListRiwayatPendidikanMahasiswa` | Mahasiswa | Mendapatkan daftar data Riwayat Pendidikan Mahasiswa dengan filter, limit, dan offset. |
| `GetListUjiMahasiswa` | Mahasiswa | Mendapatkan daftar data Uji Mahasiswa dengan filter, limit, dan offset. |
| `GetMahasiswaBimbinganDosen` | Dosen | Mengambil data Mahasiswa Bimbingan Dosen. |
| `GetMonitoringAkademikList` 🆕 | Monitoring Akademik | Mengambil daftar mahasiswa pada satu kategori monitoring akademik dengan pencarian dan pagination. |
| `GetMonitoringAkademikSummary` 🆕 | Monitoring Akademik | Mengambil ringkasan mahasiswa yang masa studinya habis, kritis, waspada, atau belum memiliki AKM pada semester tertentu. |
| `GetNilaiTransferPendidikanMahasiswa` | Mahasiswa | Mengambil data Nilai Transfer Pendidikan Mahasiswa. |
| `GetRekapIPSMahasiswa` | Rekap | Mendapatkan data rekapitulasi I P S Mahasiswa. |
| `GetRekapJumlahMahasiswa` | Mahasiswa | Mendapatkan data rekapitulasi Jumlah Mahasiswa. |
| `GetRekapKHSMahasiswa` | Rekap | Mendapatkan data rekapitulasi K H S Mahasiswa. |
| `GetRekapKRSMahasiswa` | Rekap | Mendapatkan data rekapitulasi K R S Mahasiswa. |
| `GetRiwayatNilaiMahasiswa` | Nilai | Mengambil data Riwayat Nilai Mahasiswa. |
| `GetRiwayatNilaiMahasiswaKomponenEvaluasi` | Nilai | Mengambil data Riwayat Nilai Mahasiswa Komponen Evaluasi. |
| `GetStatusMahasiswa` | Referensi | Mengambil data Status Mahasiswa. |
| `GetTranskripMahasiswa` | Mahasiswa | Mengambil data Transkrip Mahasiswa. |
| `HitungTranskripAngkatan` | Mata Kuliah | Fungsi webservice untuk Hitung Transkrip Angkatan. |
| `InsertAktivitasMBKMFlagship` 🆕 | Mahasiswa | Menambahkan data baru untuk Aktivitas M B K M Flagship. |
| `InsertAktivitasMahasiswa` | Mahasiswa | Menambahkan data baru untuk Aktivitas Mahasiswa. |
| `InsertAnggotaAktivitasKampusMahasiswa` 🆕 | Kurikulum | Menambahkan data baru untuk Anggota Aktivitas Kampus Mahasiswa. |
| `InsertAnggotaAktivitasMahasiswa` | Kurikulum | Menambahkan data baru untuk Anggota Aktivitas Mahasiswa. |
| `InsertBimbingMahasiswa` | Mahasiswa | Menambahkan data baru untuk Bimbing Mahasiswa. |
| `InsertBiodataMahasiswa` | Mahasiswa | Menambahkan data baru untuk Biodata Mahasiswa. |
| `InsertMahasiswaLulusDO` | Mahasiswa | Menambahkan data baru untuk Mahasiswa Lulus D O. |
| `InsertNilaiTransferPendidikanMahasiswa` | Mahasiswa | Menambahkan data baru untuk Nilai Transfer Pendidikan Mahasiswa. |
| `InsertPerkuliahanMahasiswa` | Mahasiswa | Menambahkan data baru untuk Perkuliahan Mahasiswa. |
| `InsertPerubahanRiwayatPendidikan` | Mahasiswa | Menambahkan data baru untuk Perubahan Riwayat Pendidikan. |
| `InsertPrestasiMahasiswa` | Mahasiswa | Menambahkan data baru untuk Prestasi Mahasiswa. |
| `InsertRiwayatPendidikanMahasiswa` | Mahasiswa | Menambahkan data baru untuk Riwayat Pendidikan Mahasiswa. |
| `InsertTranskripMahasiswa` | Mahasiswa | Menambahkan data baru untuk Transkrip Mahasiswa. |
| `InsertUjiMahasiswa` | Mahasiswa | Menambahkan data baru untuk Uji Mahasiswa. |
| `KlaimMahasiswaLampau` 🆕 | Periode Lampau | Fungsi webservice untuk Klaim Mahasiswa Lampau. |
| `RestoreBiodataMahasiswa` 🆕 | Mahasiswa | Memulihkan / mengembalikan data terhapus untuk Biodata Mahasiswa. |
| `RestorePrestasiMahasiswa` 🆕 | Mahasiswa | Memulihkan / mengembalikan data terhapus untuk Prestasi Mahasiswa. |
| `RestoreRiwayatPendidikanMahasiswa` 🆕 | Mahasiswa | Memulihkan / mengembalikan data terhapus untuk Riwayat Pendidikan Mahasiswa. |
| `ResyncMahasiswaLulusDO` 🆕 | Mahasiswa | Menandai data Mahasiswa Lulus / DO yang sudah tersinkronisasi agar dikirim ulang pada sinkronisasi berikutnya. |
| `UpdateAktivitasMahasiswa` | Mahasiswa | Memperbarui / mengubah data Aktivitas Mahasiswa. |
| `UpdateAnggotaAktivitasKampusMahasiswa` 🆕 | Kurikulum | Memperbarui / mengubah data Anggota Aktivitas Kampus Mahasiswa. |
| `UpdateBimbingMahasiswa` | Mahasiswa | Memperbarui / mengubah data Bimbing Mahasiswa. |
| `UpdateBiodataMahasiswa` | Mahasiswa | Memperbarui / mengubah data Biodata Mahasiswa. |
| `UpdateMahasiswaLulusDO` | Mahasiswa | Memperbarui / mengubah data Mahasiswa Lulus D O. |
| `UpdateNilaiTransferPendidikanMahasiswa` | Mahasiswa | Memperbarui / mengubah data Nilai Transfer Pendidikan Mahasiswa. |
| `UpdatePerkuliahanMahasiswa` | Mahasiswa | Memperbarui / mengubah data Perkuliahan Mahasiswa. |
| `UpdatePerubahanRiwayatPendidikan` | Mahasiswa | Memperbarui / mengubah data Perubahan Riwayat Pendidikan. |
| `UpdatePrestasiMahasiswa` | Mahasiswa | Memperbarui / mengubah data Prestasi Mahasiswa. |
| `UpdateRiwayatPendidikanMahasiswa` | Mahasiswa | Memperbarui / mengubah data Riwayat Pendidikan Mahasiswa. |
| `UpdateUjiMahasiswa` | Mahasiswa | Memperbarui / mengubah data Uji Mahasiswa. |

### Dosen & Pengajar — 28 fungsi (`katalog-ws-v4/dosen.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteDosenPembimbing` | Dosen & Pengajar | Menghapus data Dosen Pembimbing. |
| `DeleteDosenPengajarKelasKuliah` | Dosen | Menghapus data Dosen Pengajar Kelas Kuliah. |
| `ExportDataMengajarDosen` | Export Data | Mengekspor rekapitulasi data Data Mengajar Dosen. |
| `ExportDataPenugasanDosen` 🆕 | Export Data | Mengekspor rekapitulasi data Data Penugasan Dosen. |
| `ExportDataPenugasanDosenProdi` | Export Data | Mengekspor rekapitulasi data Data Penugasan Dosen Prodi. |
| `GetAktivitasMengajarDosen` | Dosen | Mengambil data Aktivitas Mengajar Dosen. |
| `GetCountAktivitasMengajarDosen` | Dosen | Menghitung total baris data Aktivitas Mengajar Dosen sesuai kriteria filter. |
| `GetCountDosen` | Dosen | Menghitung total baris data Dosen sesuai kriteria filter. |
| `GetCountDosenPembimbing` | Dosen | Menghitung total baris data Dosen Pembimbing sesuai kriteria filter. |
| `GetCountDosenPengajarKelasKuliah` | Dosen | Menghitung total baris data Dosen Pengajar Kelas Kuliah sesuai kriteria filter. |
| `GetCountPenugasanSemuaDosen` | Dosen | Menghitung total baris data Penugasan Semua Dosen sesuai kriteria filter. |
| `GetDetailBiodataDosen` 🆕 | Dosen | Mendapatkan rincian/detail data Biodata Dosen. |
| `GetDetailPenugasanDosen` | Dosen | Mendapatkan rincian/detail data Penugasan Dosen. |
| `GetDosenPembimbing` | Dosen | Mengambil data Dosen Pembimbing. |
| `GetDosenPengajarKelasKuliah` | Dosen | Mengambil data Dosen Pengajar Kelas Kuliah. |
| `GetListDosen` | Dosen | Mendapatkan daftar data Dosen dengan filter, limit, dan offset. |
| `GetListPenugasanDosen` | Dosen | Mendapatkan daftar data Penugasan Dosen dengan filter, limit, dan offset. |
| `GetListPenugasanSemuaDosen` | Dosen | Mendapatkan daftar data Penugasan Semua Dosen dengan filter, limit, dan offset. |
| `GetRekapJumlahDosen` | Rekap | Mendapatkan data rekapitulasi Jumlah Dosen. |
| `GetRiwayatFungsionalDosen` | Dosen | Mengambil data Riwayat Fungsional Dosen. |
| `GetRiwayatPangkatDosen` | Dosen | Mengambil data Riwayat Pangkat Dosen. |
| `GetRiwayatPendidikanDosen` | Dosen & Pengajar | Mengambil data Riwayat Pendidikan Dosen. |
| `GetRiwayatPenelitianDosen` | Dosen | Mengambil data Riwayat Penelitian Dosen. |
| `GetRiwayatSertifikasiDosen` | Dosen | Mengambil data Riwayat Sertifikasi Dosen. |
| `InsertDosenPembimbing` | Dosen & Pengajar | Menambahkan data baru untuk Dosen Pembimbing. |
| `InsertDosenPengajarKelasKuliah` | Dosen | Menambahkan data baru untuk Dosen Pengajar Kelas Kuliah. |
| `RestoreAjarDosen` 🆕 | Dosen & Pengajar | Memulihkan / mengembalikan data terhapus untuk Ajar Dosen. |
| `UpdateDosenPengajarKelasKuliah` | Dosen | Memperbarui / mengubah data Dosen Pengajar Kelas Kuliah. |

### Kelas & Perkuliahan — 32 fungsi (`katalog-ws-v4/perkuliahan.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteKelasKuliah` | Kelas Kuliah | Menghapus data Kelas Kuliah. |
| `DeleteKomponenEvaluasiKelas` | Kelas Kuliah | Menghapus data Komponen Evaluasi Kelas. |
| `DeleteMatkulKurikulum` | Kelas Kuliah | Menghapus data Matkul Kurikulum. |
| `DeletePeriodePerkuliahan` | Periode Perkuliahan | Menghapus data Periode Perkuliahan. |
| `DeletePesertaKelasKuliah` | Kelas Kuliah | Menghapus data Peserta Kelas Kuliah. |
| `ExportDataAktivitasKuliah` | Kelas Kuliah | Mengekspor rekapitulasi data Data Aktivitas Kuliah. |
| `ExportDataKelasPerkuliahan` | Export Data | Mengekspor rekapitulasi data Data Kelas Perkuliahan. |
| `GetCountKelasKuliah` | Kelas Kuliah | Menghitung total baris data Kelas Kuliah sesuai kriteria filter. |
| `GetCountNilaiPerkuliahanKelas` | Nilai | Menghitung total baris data Nilai Perkuliahan Kelas sesuai kriteria filter. |
| `GetCountPeriodePerkuliahan` | Periode Perkuliahan | Menghitung total baris data Periode Perkuliahan sesuai kriteria filter. |
| `GetCountPesertaKelasKuliah` | Kelas Kuliah | Menghitung total baris data Peserta Kelas Kuliah sesuai kriteria filter. |
| `GetDetailKelasKuliah` | Kelas Kuliah | Mendapatkan rincian/detail data Kelas Kuliah. |
| `GetDetailNilaiPerkuliahanKelas` | Nilai | Mendapatkan rincian/detail data Nilai Perkuliahan Kelas. |
| `GetDetailPeriodePerkuliahan` | Periode Perkuliahan | Mendapatkan rincian/detail data Periode Perkuliahan. |
| `GetListKelasKuliah` | Kelas Kuliah | Mendapatkan daftar data Kelas Kuliah dengan filter, limit, dan offset. |
| `GetListKomponenEvaluasiKelas` | Kelas Kuliah | Mendapatkan daftar data Komponen Evaluasi Kelas dengan filter, limit, dan offset. |
| `GetListNilaiPerkuliahanKelas` | Nilai | Mendapatkan daftar data Nilai Perkuliahan Kelas dengan filter, limit, dan offset. |
| `GetListPeriodeJalurPendaftaranPerkuliahan` | Periode Perkuliahan | Mendapatkan daftar data Periode Jalur Pendaftaran Perkuliahan dengan filter, limit, dan offset. |
| `GetListPeriodePerkuliahan` | Periode Perkuliahan | Mendapatkan daftar data Periode Perkuliahan dengan filter, limit, dan offset. |
| `GetPesertaKelasKuliah` | Kelas Kuliah | Mengambil data Peserta Kelas Kuliah. |
| `InsertKelasKuliah` | Kelas Kuliah | Menambahkan data baru untuk Kelas Kuliah. |
| `InsertKomponenEvaluasiKelas` | Kelas Kuliah | Menambahkan data baru untuk Komponen Evaluasi Kelas. |
| `InsertPeriodeJalurPendaftarPerkuliahan` | Periode Perkuliahan | Menambahkan data baru untuk Periode Jalur Pendaftar Perkuliahan. |
| `InsertPeriodePerkuliahan` | Periode Perkuliahan | Menambahkan data baru untuk Periode Perkuliahan. |
| `InsertPesertaKelasKuliah` | Kelas Kuliah | Menambahkan data baru untuk Peserta Kelas Kuliah. |
| `SalinKomponenEvaluasiMatkul` | Kelas Kuliah | Fungsi webservice untuk Salin Komponen Evaluasi Matkul. |
| `UpdateKelasKuliah` | Kelas Kuliah | Memperbarui / mengubah data Kelas Kuliah. |
| `UpdateKomponenEvaluasiKelas` | Kelas Kuliah | Memperbarui / mengubah data Komponen Evaluasi Kelas. |
| `UpdateNilaiPerkuliahanKelas` | Kelas Kuliah | Memperbarui / mengubah data Nilai Perkuliahan Kelas. |
| `UpdateNilaiPerkuliahanKelasKomponenEvaluasi` | Kelas Kuliah | Memperbarui / mengubah data Nilai Perkuliahan Kelas Komponen Evaluasi. |
| `UpdatePeriodeJalurPendaftarPerkuliahan` | Periode Perkuliahan | Memperbarui / mengubah data Periode Jalur Pendaftar Perkuliahan. |
| `UpdatePeriodePerkuliahan` | Periode Perkuliahan | Memperbarui / mengubah data Periode Perkuliahan. |

### Nilai & Evaluasi — 13 fungsi (`katalog-ws-v4/nilai.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteRencanaEvaluasi` | Rencana Evaluasi | Melakukan soft delete data Rencana Evaluasi. Enam komponen dasar wajib dipertahankan; penghapusan hanya diperbolehkan ketika jumlah data lebih dari 6 dan komponen yang dipilih merupakan data tambahan/duplikat. |
| `DeleteSkalaNilaiProdi` | Nilai & Evaluasi | Menghapus data Skala Nilai Prodi. |
| `GetCountRencanaEvaluasi` | Rencana Evaluasi | Menghitung total baris data Rencana Evaluasi sesuai kriteria filter. |
| `GetCountSkalaNilaiProdi` | Nilai | Menghitung total baris data Skala Nilai Prodi sesuai kriteria filter. |
| `GetDetailSkalaNilaiProdi` | Nilai & Evaluasi | Mendapatkan rincian/detail data Skala Nilai Prodi. |
| `GetJenisEvaluasi` | Referensi | Mengambil data Jenis Evaluasi. |
| `GetListRencanaEvaluasi` | Rencana Evaluasi | Mendapatkan daftar data Rencana Evaluasi dengan filter, limit, dan offset. |
| `GetListSkalaNilaiProdi` | Nilai | Mendapatkan daftar data Skala Nilai Prodi dengan filter, limit, dan offset. |
| `GetPerhitunganSKS` | Nilai | Mengambil data Perhitungan S K S. |
| `InsertRencanaEvaluasi` | Rencana Evaluasi | Menambahkan data baru untuk Rencana Evaluasi. |
| `InsertSkalaNilaiProdi` | Nilai | Menambahkan data baru untuk Skala Nilai Prodi. |
| `UpdateRencanaEvaluasi` | Rencana Evaluasi | Memperbarui data Rencana Evaluasi. Bobot dan deskripsi enam komponen dasar dapat diubah, tetapi identitas jenis/nama komponen dasar tidak dapat diganti. Perubahan identitas hanya diperbolehkan untuk data tambahan/duplikat ketika jumlah data lebih dari 6. |
| `UpdateSkalaNilaiProdi` | Nilai | Memperbarui / mengubah data Skala Nilai Prodi. |

### Kurikulum & Mata Kuliah — 27 fungsi (`katalog-ws-v4/kurikulum.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteKurikulum` | Kurikulum | Menghapus data Kurikulum. |
| `DeleteMataKuliah` | Kurikulum & Mata Kuliah | Menghapus data Mata Kuliah. |
| `DeleteSubstansiKuliah` | Substansi | Menghapus data Substansi Kuliah. |
| `ExportDataMatkulProdi` | Export Data | Mengekspor rekapitulasi data Data Matkul Prodi. |
| `GetCountKurikulum` | Kurikulum | Menghitung total baris data Kurikulum sesuai kriteria filter. |
| `GetCountMataKuliah` | Mata Kuliah | Menghitung total baris data Mata Kuliah sesuai kriteria filter. |
| `GetCountMatkulKurikulum` | Mata Kuliah | Menghitung total baris data Matkul Kurikulum sesuai kriteria filter. |
| `GetCountSubstansi` 🆕 | Mata Kuliah | Menghitung total baris data Substansi sesuai kriteria filter. |
| `GetCountSubstansiKuliah` | Substansi | Menghitung total baris data Substansi Kuliah sesuai kriteria filter. |
| `GetDetailKurikulum` | Kurikulum | Mendapatkan rincian/detail data Kurikulum. |
| `GetDetailMataKuliah` | Mata Kuliah | Mendapatkan rincian/detail data Mata Kuliah. |
| `GetJenisSubstansi` | Referensi | Mengambil data Jenis Substansi. |
| `GetKurikulum` | Referensi | Mengambil data Kurikulum. |
| `GetListKurikulum` | Kurikulum | Mendapatkan daftar data Kurikulum dengan filter, limit, dan offset. |
| `GetListMataKuliah` | Mata Kuliah | Mendapatkan daftar data Mata Kuliah dengan filter, limit, dan offset. |
| `GetListSubstansiKuliah` | Substansi | Mendapatkan daftar data Substansi Kuliah dengan filter, limit, dan offset. |
| `GetMataKuliah` 🆕 | Mata Kuliah | Mengambil data Mata Kuliah. |
| `GetMatkulKurikulum` | Mata Kuliah | Mengambil data Matkul Kurikulum. |
| `GetSubstansi` 🆕 | Mata Kuliah | Mengambil data Substansi. |
| `InsertKurikulum` | Kurikulum | Menambahkan data baru untuk Kurikulum. |
| `InsertMataKuliah` | Mata Kuliah | Menambahkan data baru untuk Mata Kuliah. |
| `InsertMatkulKurikulum` | Kurikulum | Menambahkan data baru untuk Matkul Kurikulum. |
| `InsertSubstansiKuliah` | Substansi | Menambahkan data baru untuk Substansi Kuliah. |
| `UpdateKurikulum` | Kurikulum | Memperbarui / mengubah data Kurikulum. |
| `UpdateMataKuliah` | Mata Kuliah | Memperbarui / mengubah data Mata Kuliah. |
| `UpdateMatkulKurikulum` | Kurikulum | Memperbarui / mengubah data Matkul Kurikulum. |
| `UpdateSubstansiKuliah` | Substansi | Memperbarui / mengubah data Substansi Kuliah. |

### Aktivitas & MBKM — 6 fungsi (`katalog-ws-v4/aktivitas.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteAnggotaAktivitasKampusMerdeka` 🆕 | Konversi Kampus Merdeka | Menghapus data Anggota Aktivitas Kampus Merdeka. |
| `DeleteKonversiKampusMerdeka` | Konversi Kampus Merdeka | Menghapus data Konversi Kampus Merdeka. |
| `GetCountKonversiKampusMerdeka` | Konversi Kampus Merdeka | Menghitung total baris data Konversi Kampus Merdeka sesuai kriteria filter. |
| `GetListKonversiKampusMerdeka` | Konversi Kampus Merdeka | Mendapatkan daftar data Konversi Kampus Merdeka dengan filter, limit, dan offset. |
| `InsertKonversiKampusMerdeka` | Konversi Kampus Merdeka | Menambahkan data baru untuk Konversi Kampus Merdeka. |
| `UpdateKonversiKampusMerdeka` | Konversi Kampus Merdeka | Memperbarui / mengubah data Konversi Kampus Merdeka. |

### Rekapitulasi & Export — 1 fungsi (`katalog-ws-v4/rekap.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `GetRekapLaporan` | Rekap | Mendapatkan rekap pelaporan per program studi dan periode, meliputi mahasiswa baru, kelas perkuliahan, KRS, aktivitas kuliah, dan nilai mahasiswa. |

### Data Referensi / Master — 35 fungsi (`katalog-ws-v4/referensi.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `GetAgama` | Referensi | Mengambil data Agama. |
| `GetAlatTransportasi` | Referensi | Mengambil data Alat Transportasi. |
| `GetAllProdi` | Referensi | Mengambil data All Prodi. |
| `GetBentukPendidikan` | Referensi | Mengambil data Bentuk Pendidikan. |
| `GetCountPerguruanTinggi` | Referensi | Menghitung total baris data Perguruan Tinggi sesuai kriteria filter. |
| `GetCountProdi` | Referensi | Menghitung total baris data Prodi sesuai kriteria filter. |
| `GetFakultas` | Referensi | Mengambil data Fakultas. |
| `GetIkatanKerjaSdm` | Referensi | Mengambil data Ikatan Kerja Sdm. |
| `GetJabfung` | Referensi | Mengambil data Jabfung. |
| `GetJalurMasuk` | Referensi | Mengambil data Jalur Masuk. |
| `GetJenisKeluar` | Referensi | Mengambil data Jenis Keluar. |
| `GetJenisPendaftaran` | Referensi | Mengambil data Jenis Pendaftaran. |
| `GetJenisSMS` | Referensi | Mengambil data Jenis S M S. |
| `GetJenisSertifikasi` | Referensi | Mengambil data Jenis Sertifikasi. |
| `GetJenisTinggal` | Referensi | Mengambil data Jenis Tinggal. |
| `GetJenjangPendidikan` | Referensi | Mengambil data Jenjang Pendidikan. |
| `GetKategoriKegiatan` | Referensi | Mengambil data Kategori Kegiatan. |
| `GetKebutuhanKhusus` | Referensi | Mengambil data Kebutuhan Khusus. |
| `GetLembagaPengangkat` | Referensi | Mengambil data Lembaga Pengangkat. |
| `GetLevelWilayah` | Referensi | Mengambil data Level Wilayah. |
| `GetListBidangMinat` | Referensi | Mendapatkan daftar data Bidang Minat dengan filter, limit, dan offset. |
| `GetNegara` | Referensi | Mengambil data Negara. |
| `GetPangkatGolongan` | Referensi | Mengambil data Pangkat Golongan. |
| `GetPekerjaan` | Referensi | Mengambil data Pekerjaan. |
| `GetPembiayaan` | Referensi | Mengambil data Pembiayaan. |
| `GetPenghasilan` | Referensi | Mengambil data Penghasilan. |
| `GetPeriode` | Referensi | Mengambil data Periode. |
| `GetPeriodeLampau` | Referensi | Mengambil data Periode Lampau. |
| `GetProdi` | Referensi | Mengambil data Prodi. |
| `GetSemester` | Referensi | Mengambil data Semester. |
| `GetStatusKeaktifanPegawai` | Referensi | Mengambil data Status Keaktifan Pegawai. |
| `GetStatusKepegawaian` | Referensi | Mengambil data Status Kepegawaian. |
| `GetTahunAjaran` | Referensi | Mengambil data Tahun Ajaran. |
| `GetTingkatPrestasi` | Referensi | Mengambil data Tingkat Prestasi. |
| `GetWilayah` | Referensi | Mengambil data Wilayah. |

### Lainnya — 8 fungsi (`katalog-ws-v4/lainnya.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteRencanaPembelajaran` | Rencana Pembelajaran | Menghapus data Rencana Pembelajaran. |
| `GetCountRencanaPembelajaran` | Rencana Pembelajaran | Menghitung total baris data Rencana Pembelajaran sesuai kriteria filter. |
| `GetDataTerhapus` | Lainnya & Utilitas | Mengambil data Data Terhapus. |
| `GetJenisPrestasi` | Lainnya & Utilitas | Mengambil data Jenis Prestasi. |
| `GetListDaftarLampau` | Periode Lampau | Mendapatkan daftar data Daftar Lampau dengan filter, limit, dan offset. |
| `GetListRencanaPembelajaran` | Rencana Pembelajaran | Mendapatkan daftar data Rencana Pembelajaran dengan filter, limit, dan offset. |
| `InsertRencanaPembelajaran` | Rencana Pembelajaran | Menambahkan data baru untuk Rencana Pembelajaran. |
| `UpdateRencanaPembelajaran` | Rencana Pembelajaran | Memperbarui / mengubah data Rencana Pembelajaran. |

### Generic CRUD (tersembunyi dari katalog UI) — 6 fungsi (`katalog-ws-v4/generic.md`)

| Aksi | Folder | Keterangan katalog |
|---|---|---|
| `DeleteRecord` 🆕 | Generic CRUD | Menghapus 1 baris data pada tabel tertentu berdasarkan key. |
| `GetCountRecordset` 🆕 | Generic CRUD | Menghitung jumlah total baris recordset pada tabel berdasarkan filter. |
| `GetRecord` 🆕 | Generic CRUD | Mendapatkan tepat 1 baris data tunggal dari tabel tertentu dengan filter kondisi. |
| `GetRecordset` 🆕 | Generic CRUD | Mendapatkan sekumpulan baris recordset dari tabel dengan filter, ordering, limit, dan offset. |
| `InsertRecord` 🆕 | Generic CRUD | Menyisipkan (insert) 1 baris data baru ke tabel tertentu. |
| `UpdateRecord` 🆕 | Generic CRUD | Memperbarui (update) data pada tabel tertentu berdasarkan key pencocokan. |

