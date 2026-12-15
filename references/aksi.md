# Katalog aksi Neo Feeder (hasil verifikasi instalasi)

223 aksi terverifikasi: 213 tercantum pada halaman dokumentasi bawaan instalasi
(`GET https://<host>/ws/<file>.php`), 9 aksi aktif tapi **tidak** tercantum di sana, dan
`GetKurikulum` yang aktif tetapi tidak punya entri `GetDictionary`.

Tanda: **†** = tidak tercantum di halaman dokumentasi instalasi.

Neo Feeder 4.x mencantumkan 247 aksi di halaman `#/webservice` — 223 aksi di sini plus 24 aksi
baru (monitoring akademik, restore, resync lulus/DO, klaim mahasiswa lampau, Generic CRUD, …).
Lihat `katalog-ws-v4.md`; aksi baru itu belum diverifikasi lewat panggilan.

Cara memastikan sebuah aksi ada: `GetDictionary` dengan `{"fungsi":"<NamaAksi>"}`.
`error_code 13` = tidak ada entri kamus — belum tentu aksinya tidak ada (`GetKurikulum`
menjawab 13 tapi berfungsi). Jangan memanggil nama karangan langsung: aksi tak dikenal
membuat request **menggantung tanpa respons**.

## Autentikasi & sistem

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `GetAllPT` | filter/order/limit/offset | Mendapatkan semua data perguruan tinggi |
| `GetDictionary` | — | Mendapatkan dictionary fungsi ws |
| `GetPeriode` | filter/order/limit/offset | Mendapatkan periode aktif |
| `GetPeriodeLampau` | filter/order/limit/offset | Mendapatkan pembukaan periode lampau |
| `GetProfilPT` | filter/order/limit/offset | Mendapatkan profil PT |
| `GetToken` | — | Mendapatkan token |

## Program studi, fakultas & semester

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `GetAllProdi` | filter/order/limit/offset | Mendapatkan semua data program studi |
| `GetFakultas` | filter/order/limit/offset | Mendapatkan fakultas |
| `GetListBidangMinat` | filter/order/limit/offset | Mendapatkan data bidang minat PT |
| `GetProdi` | filter/order/limit/offset | Mendapatkan program studi |
| `GetSemester` | filter/order/limit/offset | Mendapatkan semester |

## Referensi (kode master)

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `GetAgama` | filter/order/limit/offset | Mendapatkan agama |
| `GetAlatTransportasi` | filter/order/limit/offset | Mendaptakan alat transportasi |
| `GetBentukPendidikan` | filter/order/limit/offset | Mendapatkan bentuk pendidikan |
| `GetIkatanKerjaSdm` | filter/order/limit/offset | Mendapatkan ikatan kerja sdm |
| `GetJabfung` | filter/order/limit/offset | Mendapatkan jabatan fungsional |
| `GetJalurMasuk` | filter/order/limit/offset | Mendapatkan jalur masuk |
| `GetJenisAktivitasMahasiswa` | filter/order/limit/offset | Mendaptakan jenis aktivitas mahasiswa |
| `GetJenisEvaluasi` | filter/order/limit/offset | Mendapatkan jenis evaluasi |
| `GetJenisKeluar` | filter/order/limit/offset | Mendapatkan jenis keluar |
| `GetJenisPendaftaran` | filter/order/limit/offset | Mendapatkan jenis pendaftaran |
| `GetJenisPrestasi` | filter/order/limit/offset | Mendaptakan jenis prestasi |
| `GetJenisSMS` | filter/order/limit/offset | Mendapatkan jenis SMS |
| `GetJenisSertifikasi` | filter/order/limit/offset | Mendapatkan jenis seritifikasi |
| `GetJenisSubstansi` | filter/order/limit/offset | Mendapatkan jenis substansi |
| `GetJenisTinggal` | filter/order/limit/offset | Mendapatkan jenis tinggal |
| `GetJenjangPendidikan` | filter/order/limit/offset | Mendapatkan jenjang pendidikan |
| `GetKategoriKegiatan` | filter/order/limit/offset | Mendaptakan kategori kegiatan |
| `GetKebutuhanKhusus` | filter/order/limit/offset | Mendapatkan kebutuhan khusus |
| `GetLembagaPengangkat` | filter/order/limit/offset | Mendapatkan lembaga pengangkat |
| `GetLevelWilayah` | filter/order/limit/offset | Mendapatkan level wilayah |
| `GetNegara` | filter/order/limit/offset | Mendapatkan negara |
| `GetPangkatGolongan` | filter/order/limit/offset | Mendapatkan pangkat golongan |
| `GetPekerjaan` | filter/order/limit/offset | Mendapatkan pekerjaan |
| `GetPembiayaan` | filter/order/limit/offset | Mendaptakan pembiayaan |
| `GetPenghasilan` | filter/order/limit/offset | Mendapatkan penghasilan |
| `GetStatusKeaktifanPegawai` | filter/order/limit/offset | Mendapatkan status keaktifan pegawai |
| `GetStatusKepegawaian` | filter/order/limit/offset | Mendapatkan status kepegawaian |
| `GetStatusMahasiswa` | filter/order/limit/offset | Mendapatkan status mahasiswa |
| `GetTahunAjaran` | filter/order/limit/offset | Mendapatkan tahun ajaran |
| `GetTingkatPrestasi` | filter/order/limit/offset | Mendaptakan tingkat prestasi |
| `GetWilayah` | filter/order/limit/offset | Mendapatkan wilayah |

## Mahasiswa — biodata

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteBiodataMahasiswa` | key | Menghapus biodata mahasiswa |
| `GetBiodataMahasiswa` | filter/order/limit/offset | Mendapatkan biodata mahasiswa |
| `GetDataLengkapMahasiswaProdi` | filter/order/limit/offset | Mendapatkan data lengkap mahasiswa prodi |
| `GetDataTerhapus` | filter/order/limit/offset | Mendapatkan biodata mahasiswa yang sudah terhapus |
| `GetListDaftarLampau` | filter/order/limit/offset | Mendapatkan daftar mahasiswa periode lampau |
| `GetListMahasiswa` | filter/order/limit/offset | Mendapatkan daftar mahasiswa |
| `InsertBiodataMahasiswa` | record | Menambah biodata mahasiswa |
| `UpdateBiodataMahasiswa` | key, record | Mengubah biodata mahasiswa |

## Mahasiswa — riwayat pendidikan

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteRiwayatPendidikanMahasiswa` | key | Menghapus riwayat pendidikan mahasiswa |
| `GetListPerubahanRiwayatPendidikan` | filter/order/limit/offset | Mendapatkan list perubahan prodi |
| `GetListRiwayatPendidikanMahasiswa` | filter/order/limit/offset | Mendapatkan daftar riwayat pendidikan mahasiswa |
| `InsertPerubahanRiwayatPendidikan` | record | Mengubah fakultas yang mengampu menjadi program studi |
| `InsertRiwayatPendidikanMahasiswa` | record | Menambah riwayat pendidikan mahasiswa |
| `UpdatePerubahanRiwayatPendidikan` | key, record | Mengubah hasil dari ubah fakultas ke program studi |
| `UpdateRiwayatPendidikanMahasiswa` | key, record | Mengubah riwayat pendidikan mahasiswa |

## Dosen & penugasan

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteDosenPembimbing` | key | Menghapus dosen pembimbing |
| `DetailBiodataDosen` | — | Mendapatkan detail biodata dosen |
| `GetAktivitasMengajarDosen` | filter/order/limit/offset | Mendapatkan daftar aktivitas mengajar dosen |
| `GetDetailPenugasanDosen` | filter/order/limit/offset | Mendapatkan detail penugasan dosen |
| `GetDosenPembimbing` | filter/order/limit/offset | Mendapatkan daftar dosen pembimbing mahasiswa |
| `GetListDosen` | filter/order/limit/offset | Mendapatkan daftar dosen |
| `GetListPenugasanDosen` | filter/order/limit/offset | Mendapatkan daftar penugasan dosen |
| `GetListPenugasanSemuaDosen` | filter/order/limit/offset | Mendapatkan daftar semua penugasan dosen |
| `GetMahasiswaBimbinganDosen` | filter/order/limit/offset | Mendapatkan daftar mahasiswa bimbingan dosen |
| `GetRiwayatFungsionalDosen` | filter/order/limit/offset | Mendapatkan daftar riwayat fungsional dosen |
| `GetRiwayatPangkatDosen` | filter/order/limit/offset | Mendapatkan daftar riwayat pangkat golongan dosen |
| `GetRiwayatPendidikanDosen` | filter/order/limit/offset | Mendapatkan daftar riwayat pendidikan dosen |
| `GetRiwayatPenelitianDosen` | filter/order/limit/offset | Mendapatkan daftar riewayat penelitian dosen |
| `GetRiwayatSertifikasiDosen` | filter/order/limit/offset | Mendapatkan daftar riwayat sertifikasi dosen |
| `InsertDosenPembimbing` | record | Menambah dosen pembimbing |

## Mata kuliah & substansi

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteMataKuliah` | key | Menghapus mata kuliah |
| `DeleteSubstansiKuliah` | key | Menghapus substansi kuliah |
| `GetDetailMataKuliah` | filter/order/limit/offset | Mendapatkan detail mata kuliah |
| `GetListMataKuliah` | filter/order/limit/offset | Mendapatkan daftar mata kuliah |
| `GetListSubstansiKuliah` | filter/order/limit/offset | Mendapatkan substansi kuliah |
| `InsertMataKuliah` | record | Menambah mata kuliah |
| `InsertSubstansiKuliah` | record | Menambah substansi kuliah |
| `UpdateMataKuliah` | key, record | Mengubah mata kuliah |
| `UpdateSubstansiKuliah` | key, record | Mengubah substansi kuliah |

## Kurikulum

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteKurikulum` | key | Menghapus kurikulum |
| `DeleteMatkulKurikulum` | key | Menghapus mata kuliah kurikulum |
| `GetDetailKurikulum` | filter/order/limit/offset | Mendapatkan detail kurikulum |
| `GetKurikulum` † | — | tidak terdokumentasi di instalasi |
| `GetListKurikulum` | filter/order/limit/offset | Mendapatkan daftar kurikulum |
| `GetMatkulKurikulum` | filter/order/limit/offset | Mendapatkan mata kuliah kurikulum |
| `InsertKurikulum` | record | Menambah kurikulum |
| `InsertMatkulKurikulum` | record | Menambah mata kuliah kurikulum |
| `UpdateKurikulum` | key, record | Mengubah kurikulum |
| `UpdateMatkulKurikulum` † | key, record | tidak terdokumentasi di instalasi |

## RPS & rencana evaluasi

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteRencanaEvaluasi` | key | Menghapus rencana evaluasi |
| `DeleteRencanaPembelajaran` | key | Menghapus rencana pembelajaran |
| `GetListRencanaEvaluasi` | filter/order/limit/offset | Mendapatkan daftar rencana evaluasi |
| `GetListRencanaPembelajaran` | filter/order/limit/offset | Mendapatkan daftar rencana pembelajaran |
| `InsertRencanaEvaluasi` | record | Menambah rencana evaluasi |
| `InsertRencanaPembelajaran` | record | Menambah rencana pembelajaran |
| `UpdateRencanaEvaluasi` | key, record | Mengubah rencana evaluasi |
| `UpdateRencanaPembelajaran` | key, record | Mengubah rencana pembelajaran |

## Kelas kuliah

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteDosenPengajarKelasKuliah` | key | Menghapus dosen pengajar kelas kuliah |
| `DeleteKelasKuliah` | key | Menghapus kelas kuliah |
| `DeletePesertaKelasKuliah` | key | Menghapus peserta kelas kuliah |
| `GetDetailKelasKuliah` | filter/order/limit/offset | Mendapatkan detail kelas kuliah |
| `GetDosenPengajarKelasKuliah` | filter/order/limit/offset | Mendapatkan detail dosen pengajar kelas kuliah |
| `GetListKelasKuliah` | filter/order/limit/offset | Mendapatkan daftar kelas kuliah |
| `GetPerhitunganSKS` | filter/order/limit/offset | Mendapatkan perhitungan sks |
| `GetPesertaKelasKuliah` | filter/order/limit/offset | Mendapatkan detail peserta kelas kuliah |
| `InsertDosenPengajarKelasKuliah` | record | Menambah dosen pengajar kelas kuliah |
| `InsertKelasKuliah` | record | Menambah kelas kuliah |
| `InsertPesertaKelasKuliah` | record | Menambah peserta kelas kuliah |
| `UpdateDosenPengajarKelasKuliah` | key, record | Mengubah dosen pengajar kelas kuliah |
| `UpdateKelasKuliah` | key, record | Mengubah kelas kuliah |

## Komponen evaluasi, nilai & skala nilai

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteKomponenEvaluasiKelas` | key | Menghapus komponen evaluasi |
| `DeleteSkalaNilaiProdi` | key | Menghapus skala nilai prodi |
| `GetDetailNilaiPerkuliahanKelas` | filter/order/limit/offset | Mendapatkan detail nilai kelas perkuliahan |
| `GetDetailSkalaNilaiProdi` | filter/order/limit/offset | Mendapatkan detail skala nilai prodi |
| `GetListKomponenEvaluasiKelas` | filter/order/limit/offset | Mendapatkan semua data kelas komponen evaluasi |
| `GetListNilaiPerkuliahanKelas` | filter/order/limit/offset | Mendapatkan daftar nilai kelas perkuliahan |
| `GetListSkalaNilaiProdi` | filter/order/limit/offset | Mendapatkan daftar skala nilai prodi |
| `GetRiwayatNilaiMahasiswa` | filter/order/limit/offset | Mendapatkan riwayat nilai mahasiswa |
| `GetRiwayatNilaiMahasiswaKomponenEvaluasi` † | filter/order/limit/offset | tidak terdokumentasi di instalasi |
| `InsertKomponenEvaluasiKelas` † | record | tidak terdokumentasi di instalasi |
| `InsertSkalaNilaiProdi` | record | Menambah skala nilai prodi |
| `SalinKomponenEvaluasiMatkul` † | record | tidak terdokumentasi di instalasi |
| `UpdateKomponenEvaluasiKelas` † | key, record | tidak terdokumentasi di instalasi |
| `UpdateNilaiPerkuliahanKelas` | key, record | Menambahkan nilai kelas perkuliahan |
| `UpdateNilaiPerkuliahanKelasKomponenEvaluasi` † | key, record | tidak terdokumentasi di instalasi |
| `UpdateSkalaNilaiProdi` | key, record | Mengubah skala nilai prodi |

## AKM — aktivitas kuliah mahasiswa

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeletePerkuliahanMahasiswa` | key | Menghapus aktivitas kuliah mahasiswa |
| `GetDetailPerkuliahanMahasiswa` | filter/order/limit/offset | Mendapatkan detail aktivitas kuliah mahasiswa |
| `GetListPerkuliahanMahasiswa` | filter/order/limit/offset | Mendapatkan daftar aktivitas kuliah mahasiswa |
| `InsertPerkuliahanMahasiswa` | record | Menambah aktivitas kuliah mahasiswa |
| `UpdatePerkuliahanMahasiswa` | key, record | Mengubah aktivitas kuliah mahasiswa |

## Periode perkuliahan & jalur pendaftaran

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeletePeriodePerkuliahan` | key | Menghapus periode perkuliahan |
| `GetDetailPeriodePerkuliahan` | filter/order/limit/offset | Mendapatkan detail daya tampung mahasiswa baru |
| `GetListPeriodeJalurPendaftaranPerkuliahan` † | filter/order/limit/offset | tidak terdokumentasi di instalasi |
| `GetListPeriodePerkuliahan` | filter/order/limit/offset | Mendapatkan daftar daya tampung mahasiswa baru |
| `InsertPeriodeJalurPendaftarPerkuliahan` † | record | tidak terdokumentasi di instalasi |
| `InsertPeriodePerkuliahan` | record | Menambah periode perkuliahan |
| `UpdatePeriodeJalurPendaftarPerkuliahan` † | key, record | tidak terdokumentasi di instalasi |
| `UpdatePeriodePerkuliahan` | key, record | Mengubah periode perkuliahan |

## Aktivitas mahasiswa, MBKM & prestasi

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteAktivitasMahasiswa` | key | Menghapus data aktivitas mahasiswa |
| `DeleteAnggotaAktivitasMahasiswa` | key | Menghapus data anggota aktivitas mahasiswa |
| `DeleteBimbingMahasiswa` | key | Menghapus data bimbing mahasiswa |
| `DeleteKonversiKampusMerdeka` | key | Menghapus data konversi nilai aktivitas kampus merdeka (non pertukaran pelajar) |
| `DeletePrestasiMahasiswa` | key | Menghapus data prestasi mahasiswa |
| `DeleteUjiMahasiswa` | key | Menghapus data uji mahasiswa |
| `GetAktivitasKuliahMahasiswa` | filter/order/limit/offset | Mendapatkan aktivitas kuliah mahasiswa |
| `GetListAktivitasMahasiswa` | filter/order/limit/offset | Mendapatkan daftar aktivitas mahasiswa |
| `GetListAnggotaAktivitasMahasiswa` | filter/order/limit/offset | Mendapatkan daftar anggota aktivitas mahasiswa |
| `GetListBimbingMahasiswa` | filter/order/limit/offset | Mendapatkan daftar bimbing mahasiswa |
| `GetListKonversiKampusMerdeka` | filter/order/limit/offset | Mendapatkan daftar konversi nilai dari aktivitas kampus merdeka (non pertukaran pelajar) |
| `GetListPrestasiMahasiswa` | filter/order/limit/offset | Mendapatkan daftar prestasi mahasiswa |
| `GetListUjiMahasiswa` | filter/order/limit/offset | Mendapatkan daftar uji mahasiswa |
| `InsertAktivitasMahasiswa` | record | Menambah data aktivitas mahasiswa |
| `InsertAnggotaAktivitasMahasiswa` | record | Menambah data anggota aktivitas mahasiswa |
| `InsertBimbingMahasiswa` | record | Menambah data bimbing mahasiswa |
| `InsertKonversiKampusMerdeka` | record | Menambah data konversi nilai aktivitas kampus merdeka (non pertukaran pelajar) |
| `InsertPrestasiMahasiswa` | record | Menambah data prestasi mahasiswa |
| `InsertUjiMahasiswa` | record | Menambah data uji mahasiswa |
| `UpdateAktivitasMahasiswa` | key, record | Mengubah data aktivitas mahasiswa |
| `UpdateBimbingMahasiswa` | key, record | Mengubah data bimbing mahasiswa |
| `UpdateKonversiKampusMerdeka` | key, record | Mengubah data konversi nilai aktivitas kampus merdeka (non pertukaran pelajar) |
| `UpdatePrestasiMahasiswa` | key, record | Mengubah data prestasi mahasiswa |
| `UpdateUjiMahasiswa` | key, record | Mengubah data uji mahasiswa |

## Transkrip, nilai transfer & KRS

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteNilaiTransferPendidikanMahasiswa` | key | Menghapus nilai transfer mahasiswa |
| `DeleteTranskripMahasiswa` | key | Menghapus transkrip mahasiswa |
| `GetKRSMahasiswa` | filter/order/limit/offset | Mendapatkan KRS mahasiswa |
| `GetNilaiTransferPendidikanMahasiswa` | filter/order/limit/offset | Mendapatkan nilai transfer mahasiswa |
| `GetTranskripMahasiswa` | filter/order/limit/offset | Mendapatkan transkrip mahasiswa |
| `HitungTranskripAngkatan` | key | Menghitung transkrip mahasiswa per angkatan pada tiap program studi |
| `InsertNilaiTransferPendidikanMahasiswa` | record | Menambah nilai transfer mahasiswa |
| `InsertTranskripMahasiswa` | record | Menambah data transkrip mahasiswa |
| `UpdateNilaiTransferPendidikanMahasiswa` | key, record | Mengubah nilai transfer mahasiswa |

## Kelulusan & keluar

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `DeleteMahasiswaLulusDO` | key | Menghapus mahasiswa lulus / DO |
| `GetDetailMahasiswaLulusDO` | filter/order/limit/offset | Mendapatkan detail mahasiswa lulus / DO |
| `GetListMahasiswaLulusDO` | filter/order/limit/offset | Mendapatkan daftar mahasiswa lulus / DO |
| `InsertMahasiswaLulusDO` | record | Menambah mahasiswa lulus / DO |
| `UpdateMahasiswaLulusDO` | key, record | Mengubah data mahasiswa lulus / DO |

## Rekap & export

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `ExportDataAktivitasKuliah` | — | Mengekspor data aktivitas kuliah mahasiswa |
| `ExportDataKelasPerkuliahan` | — | Mengekspor data jadwal dan kelas perkuliahan |
| `ExportDataMahasiswa` | — | Mengekspor data mahasiswa pt |
| `ExportDataMahasiswaKRS` | — | Mengekspor data krs mahasiswa |
| `ExportDataMahasiswaLulus` | — | Mengekspor data mahasiswa lulus |
| `ExportDataMatkulProdi` | — | Mengekspor data mata kuliah |
| `ExportDataMengajarDosen` | — | Mengekspor data mengajar dosen |
| `ExportDataNilaiTransfer` | — | Mengekspor data nilai transfer mahasiswa |
| `ExportDataPenugasanDosenProdi` | — | Mengekspor daftar penugasan dosen per prodi |
| `GetRekapIPSMahasiswa` | filter/order/limit/offset | Mendapatkan rekapitulasi pelaporan ips mahasiswa |
| `GetRekapJumlahDosen` | filter/order/limit/offset | Mendapatkan rekapitulasi pelaporan jumlah dosen |
| `GetRekapJumlahMahasiswa` | filter/order/limit/offset | Mendapatkan rekapitulasi pelaporan jumlah mahasiswa |
| `GetRekapKHSMahasiswa` | filter/order/limit/offset | Mendapatkan rekapitulasi pelaporan khs mahasiswa |
| `GetRekapKRSMahasiswa` | filter/order/limit/offset | Mendapatkan rekapitulasi pelaporan krs mahasiswa |
| `GetRekapLaporan` | filter/order/limit/offset | Mendapatkan rekapitulasi pelaporan |

## Count

| Aksi | Bentuk parameter | Keterangan |
|---|---|---|
| `GetCountAktivitasMahasiswa` | filter/order/limit/offset | Mendapatkan jumlah data aktivitas mahasiswa |
| `GetCountAktivitasMengajarDosen` | filter/order/limit/offset | Menghitung jumlah data aktivitas mengajar dosen |
| `GetCountBiodataMahasiswa` | filter/order/limit/offset | Menghitung jumlah data biodata mahasiswa |
| `GetCountDosen` | filter/order/limit/offset | Menghitung jumlah data dosen |
| `GetCountDosenPembimbing` | filter/order/limit/offset | Menghitung jumlah data dosen pembimbing |
| `GetCountDosenPengajarKelasKuliah` | filter/order/limit/offset | Menghitung jumlah data dosen pengajar kelas kuliah |
| `GetCountKelasKuliah` | filter/order/limit/offset | Menghitung jumlah data kelas perkuliahan |
| `GetCountKonversiKampusMerdeka` | filter/order/limit/offset | Menghitung jumlah data pemadanan mata kuliah dengan aktivitas kampus merdeka (non pertukaran pelajar) |
| `GetCountKurikulum` | filter/order/limit/offset | Menghitung jumlah data kurikulum perkuliahan |
| `GetCountMahasiswa` | filter/order/limit/offset | Menghitung jumlah data mahasiswa |
| `GetCountMahasiswaBimbinganDosen` | filter/order/limit/offset | Menghitung jumlah data mahasiswa bimbingan dosen |
| `GetCountMahasiswaLulusDO` | filter/order/limit/offset | Menghitung jumlah data mahasiswa lulus / DO |
| `GetCountMataKuliah` | filter/order/limit/offset | Menghitung jumlah data mata kuliah |
| `GetCountMatkulKurikulum` | filter/order/limit/offset | Menghitung jumlah data mata kuliah kurikulum |
| `GetCountNilaiPerkuliahanKelas` | filter/order/limit/offset | Menghitung jumlah data nilai perkuliahan |
| `GetCountNilaiTransferPendidikanMahasiswa` | filter/order/limit/offset | Menghitung jumlah data nilai transfer mahasiswa |
| `GetCountPenugasanSemuaDosen` | filter/order/limit/offset | Menghitung jumlah data penugasan semua dosen |
| `GetCountPerguruanTinggi` | filter/order/limit/offset | Menghitung jumlah data semua perguruan tinggi |
| `GetCountPeriodePerkuliahan` | filter/order/limit/offset | Menghitung jumlah data periode perkuliahan |
| `GetCountPerkuliahanMahasiswa` | filter/order/limit/offset | Menghitung jumlah data perkuliahan mahasiswa |
| `GetCountPesertaKelasKuliah` | filter/order/limit/offset | Menghitung jumlah data peserta kelas perkuliahan |
| `GetCountPrestasiMahasiswa` | filter/order/limit/offset | Mendapatkan jumlah data prestasi mahasiswa |
| `GetCountProdi` | filter/order/limit/offset | Menghitung jumlah data semua program studi |
| `GetCountRencanaEvaluasi` | filter/order/limit/offset | Menghitung jumlah data rencana evaluasi |
| `GetCountRencanaPembelajaran` | filter/order/limit/offset | Menghitung jumlah data rencana pembelajaran |
| `GetCountRiwayatNilaiMahasiswa` | filter/order/limit/offset | Menghitung jumlah data riwayat nilai mahasiswa |
| `GetCountRiwayatPendidikanMahasiswa` | filter/order/limit/offset | Menghitung jumlah data riwayat pendidikan mahasiswa |
| `GetCountSkalaNilaiProdi` | filter/order/limit/offset | Menghitung jumlah data skala nilai prodi |
| `GetCountSubstansiKuliah` | filter/order/limit/offset | Menghitung jumlah data substansi kuliah |

## Aksi yang ada di kode integrasi tapi TIDAK tersedia

`GetKurikulum` tidak punya entri `GetDictionary` **tetapi aktif**. Nama lain yang diuji dan
menghasilkan request menggantung (tidak ada): seluruh keluarga `*MBKMFlagship`,
`GetDetail*` untuk entitas yang tidak punya varian Detail, `GetListProdi`/`GetListSemester`
(nama yang benar: `GetProdi`/`GetSemester`), `Salin*` selain `SalinKomponenEvaluasiMatkul`,
`GetVersi*`, `GetStatusSinkronisasi`, `Hitung*` selain `HitungTranskripAngkatan`.
