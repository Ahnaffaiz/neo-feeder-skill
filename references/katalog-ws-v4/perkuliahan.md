# Katalog WS Neo Feeder 4.x — Kelas & Perkuliahan (32 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteKelasKuliah`

Menghapus data Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteKelasKuliah",
  "token": "token",
  "key": {
    "id_kelas_kuliah": "d72b2f99-90c2-4ac3-97c2-b3307cd22c8b"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `DeleteKomponenEvaluasiKelas`

Menghapus data Komponen Evaluasi Kelas.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteKomponenEvaluasiKelas",
  "token": "token",
  "key": {
    "id_kelas_kuliah": "00a63b99-5620-4a7e-84a6-a527eac6dc1d",
    "id_jenis_evaluasi": "2",
    "nama": "-"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `DeleteMatkulKurikulum`

Menghapus data Matkul Kurikulum.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteMatkulKurikulum",
  "token": "token",
  "key": {
    "id_kurikulum": "a3a483a9-cd60-47f8-a4d8-726eedb3c4eb",
    "id_matkul": "02ec0662-da96-4983-8155-0107db135f45"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `DeletePeriodePerkuliahan`

Menghapus data Periode Perkuliahan.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeletePeriodePerkuliahan",
  "token": "token",
  "key": {
    "id_prodi": "8a6c0730-81a4-4553-b190-ac2522b15c63",
    "id_semester": "20201"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `DeletePesertaKelasKuliah`

Menghapus data Peserta Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeletePesertaKelasKuliah",
  "token": "token",
  "key": {
    "id_kelas_kuliah": "1413cb80-f375-46ca-87bb-e1badebc6ae3",
    "id_registrasi_mahasiswa": "0af7ab24-e3ce-4656-8847-a3d51e8ef5e9"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `ExportDataAktivitasKuliah`

Mengekspor rekapitulasi data Data Aktivitas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "ExportDataAktivitasKuliah",
  "token": "token",
  "order": "",
  "filter": "",
  "limit": "100",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `ExportDataKelasPerkuliahan`

Mengekspor rekapitulasi data Data Kelas Perkuliahan.  
Folder katalog: Export Data

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "ExportDataKelasPerkuliahan",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetCountKelasKuliah`

Menghitung total baris data Kelas Kuliah sesuai kriteria filter.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetCountKelasKuliah",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "10",
  "offset": "0"
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": 42
}
```

## `GetCountNilaiPerkuliahanKelas`

Menghitung total baris data Nilai Perkuliahan Kelas sesuai kriteria filter.  
Folder katalog: Nilai

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetCountNilaiPerkuliahanKelas",
  "token": "token",
  "filter": "",
  "order": "",
  "offset": "0"
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": 42
}
```

## `GetCountPeriodePerkuliahan`

Menghitung total baris data Periode Perkuliahan sesuai kriteria filter.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |

Contoh request:
```json
{
  "act": "GetCountPeriodePerkuliahan",
  "token": "token",
  "filter": ""
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": 42
}
```

## `GetCountPesertaKelasKuliah`

Menghitung total baris data Peserta Kelas Kuliah sesuai kriteria filter.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetCountPesertaKelasKuliah",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": 42
}
```

## `GetDetailKelasKuliah`

Mendapatkan rincian/detail data Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetDetailKelasKuliah",
  "token": "token",
  "filter": "id_kelas_kuliah='000dea50-0eaa-40f7-89c4-41b4b54524b5'",
  "order": "",
  "limit": "0",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetDetailNilaiPerkuliahanKelas`

Mendapatkan rincian/detail data Nilai Perkuliahan Kelas.  
Folder katalog: Nilai

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetDetailNilaiPerkuliahanKelas",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetDetailPeriodePerkuliahan`

Mendapatkan rincian/detail data Periode Perkuliahan.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetDetailPeriodePerkuliahan",
  "token": "token",
  "filter": "id_prodi='78421a2b-c804-4080-a3e2-9ec6f7b46217' and id_semester='20191'",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetListKelasKuliah`

Mendapatkan daftar data Kelas Kuliah dengan filter, limit, dan offset.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetListKelasKuliah",
  "token": "token",
  "filter": "",
  "limit": "10",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetListKomponenEvaluasiKelas`

Mendapatkan daftar data Komponen Evaluasi Kelas dengan filter, limit, dan offset.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetListKomponenEvaluasiKelas",
  "token": "token",
  "order": "",
  "filter": "",
  "limit": "10",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetListNilaiPerkuliahanKelas`

Mendapatkan daftar data Nilai Perkuliahan Kelas dengan filter, limit, dan offset.  
Folder katalog: Nilai

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetListNilaiPerkuliahanKelas",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetListPeriodeJalurPendaftaranPerkuliahan`

Mendapatkan daftar data Periode Jalur Pendaftaran Perkuliahan dengan filter, limit, dan offset.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |

Contoh request:
```json
{
  "act": "GetListPeriodeJalurPendaftaranPerkuliahan",
  "token": "token",
  "filter": ""
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetListPeriodePerkuliahan`

Mendapatkan daftar data Periode Perkuliahan dengan filter, limit, dan offset.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetListPeriodePerkuliahan",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `GetPesertaKelasKuliah`

Mengambil data Peserta Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetPesertaKelasKuliah",
  "token": "token",
  "filter": "id_kelas_kuliah in ('6bb453e7-e9f2-4427-8ca0-cbb7b04a0ae5','6bb453e7-e9f2-4427-8ca0-cbb7b04a0ae5')",
  "order": "",
  "limit": "5",
  "offset": "0"
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `InsertKelasKuliah`

Menambahkan data baru untuk Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertKelasKuliah",
  "token": "token",
  "record": {
    "id_prodi": "cb901f67-212a-4c82-bbd6-3d7e3db0c398",
    "id_semester": "20211",
    "nama_kelas_kuliah": "s2s3",
    "sks_mk": "2",
    "sks_tm": "2",
    "sks_prak": "0",
    "sks_prak_lap": "0",
    "sks_sim": "0",
    "bahasan": "20181@2018@79201@MKP 8049@M",
    "a_selenggara_pditt": 1,
    "apa_untuk_pditt": 0,
    "kapasitas": 30,
    "tanggal_mulai_efektif": "2019-09-16",
    "tanggal_akhir_efektif": "2019-10-16",
    "id_mou": null,
    "id_matkul": "76b994d7-da01-4d2f-804b-6e87f7c96e79",
    "lingkup": 1,
    "mode": "O"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_kelaskuliah": "uuid-baru"
  }
}
```

## `InsertKomponenEvaluasiKelas`

Menambahkan data baru untuk Komponen Evaluasi Kelas.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertKomponenEvaluasiKelas",
  "token": "token",
  "record": {
    "id_kelas_kuliah": "",
    "id_jenis_evaluasi": "4",
    "nama": "UTS",
    "nama_inggris": "",
    "nomor_urut": "1",
    "bobot_evaluasi": "0"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_komponenevaluasikelas": "uuid-baru"
  }
}
```

## `InsertPeriodeJalurPendaftarPerkuliahan`

Menambahkan data baru untuk Periode Jalur Pendaftar Perkuliahan.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertPeriodeJalurPendaftarPerkuliahan",
  "token": "token",
  "record": {
    "id_jalur_daftar": "1",
    "id_prodi": "9904cd6b-df31-475e-b93b-f9b7fc79513e",
    "id_semester": "20212",
    "jumlah_target_mahasiswa_baru": 40,
    "jumlah_pendaftar_ikut_seleksi": 2,
    "jumlah_pendaftar_lulus_seleksi": 2,
    "jumlah_daftar_ulang": 20,
    "jumlah_mengundurkan_diri": 2
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_periodejalurpendaftarperkuliahan": "uuid-baru"
  }
}
```

## `InsertPeriodePerkuliahan`

Menambahkan data baru untuk Periode Perkuliahan.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertPeriodePerkuliahan",
  "token": "token",
  "record": {
    "id_prodi": "9320ffa2-e3ef-4f9c-a85d-003769adc30a",
    "id_semester": "20212",
    "jumlah_target_mahasiswa_baru": 40,
    "jumlah_pendaftar_ikut_seleksi": 2,
    "jumlah_pendaftar_lulus_seleksi": 2,
    "jumlah_daftar_ulang": 20,
    "jumlah_mengundurkan_diri": 2,
    "jumlah_minggu_pertemuan": 3,
    "tanggal_awal_perkuliahan": "2019-10-16",
    "tanggal_akhir_perkuliahan": "2019-10-16"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_periodeperkuliahan": "uuid-baru"
  }
}
```

## `InsertPesertaKelasKuliah`

Menambahkan data baru untuk Peserta Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertPesertaKelasKuliah",
  "token": "token",
  "record": {
    "id_kelas_kuliah": "0241aee5-2bc4-45eb-b1bb-9ff39649c490",
    "id_registrasi_mahasiswa": "42ef1a29-2347-4227-87c1-c1b08b152792"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_pesertakelaskuliah": "uuid-baru"
  }
}
```

## `SalinKomponenEvaluasiMatkul`

Fungsi webservice untuk Salin Komponen Evaluasi Matkul.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "SalinKomponenEvaluasiMatkul",
  "token": "token",
  "key": {
    "id_kelas_kuliah": "",
    "id_matkul": ""
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id": "uuid-1",
      "nama": "Contoh Data"
    }
  ]
}
```

## `UpdateKelasKuliah`

Memperbarui / mengubah data Kelas Kuliah.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateKelasKuliah",
  "token": "token",
  "key": {
    "id_kelas_kuliah": "e39e2590-fba5-4a94-bb84-c0a16329950a"
  },
  "record": {
    "id_prodi": "1a2b1141-2aec-4f5e-a626-b447c57ddde2",
    "id_semester": "20201",
    "id_matkul": "282650c9-2098-4450-be6e-c649fc5f4a89",
    "nama_kelas_kuliah": "zzzz",
    "sks_mata_kuliah": "2",
    "sks_tatap_muka": "2",
    "sks_praktek": "0",
    "sks_praktek_lapangan": "0",
    "sks_simulasi": "0",
    "bahasan": "20181@2018@79201@MKP 8049@M",
    "kapasitas": 30,
    "tanggal_mulai_efektif": "2019-09-16",
    "tanggal_akhir_efektif": "2019-10-16",
    "lingkup": 1,
    "mode": "O"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `UpdateKomponenEvaluasiKelas`

Memperbarui / mengubah data Komponen Evaluasi Kelas.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateKomponenEvaluasiKelas",
  "token": "token",
  "record": {
    "id_kelas_kuliah": "",
    "id_jenis_evaluasi": "4",
    "nama": "UTS",
    "nama_inggris": "",
    "nomor_urut": "1",
    "bobot_evaluasi": "0"
  },
  "key": {
    "id_komponen_evaluasi": ""
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `UpdateNilaiPerkuliahanKelas`

Memperbarui / mengubah data Nilai Perkuliahan Kelas.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateNilaiPerkuliahanKelas",
  "token": "token",
  "key": {
    "id_kelas_kuliah": "0241aee5-2bc4-45eb-b1bb-9ff39649c490",
    "id_registrasi_mahasiswa": "51965ab8-52c0-4d84-a6ae-61ba0f381730"
  },
  "record": {
    "nilai_angka": "90,2",
    "nilai_huruf": "A",
    "nilai_indeks": "4.00"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `UpdateNilaiPerkuliahanKelasKomponenEvaluasi`

Memperbarui / mengubah data Nilai Perkuliahan Kelas Komponen Evaluasi.  
Folder katalog: Kelas Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateNilaiPerkuliahanKelasKomponenEvaluasi",
  "token": "token",
  "record": {
    "nilai_komponen_evaluasi": ""
  },
  "key": {
    "id_komponen_evaluasi": "",
    "id_registrasi_mahasiswa": ""
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `UpdatePeriodeJalurPendaftarPerkuliahan`

Memperbarui / mengubah data Periode Jalur Pendaftar Perkuliahan.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdatePeriodeJalurPendaftarPerkuliahan",
  "token": "token",
  "key": {
    "id_prodi": "9904cd6b-df31-475e-b93b-f9b7fc79513e",
    "id_semester": "20212",
    "id_jalur_daftar": "1"
  },
  "record": {
    "jumlah_target_mahasiswa_baru": 11,
    "jumlah_pendaftar_ikut_seleksi": 22,
    "jumlah_pendaftar_lulus_seleksi": 32,
    "jumlah_daftar_ulang": 42,
    "jumlah_mengundurkan_diri": 51
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```

## `UpdatePeriodePerkuliahan`

Memperbarui / mengubah data Periode Perkuliahan.  
Folder katalog: Periode Perkuliahan

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdatePeriodePerkuliahan",
  "token": "token",
  "key": {
    "id_prodi": "55b58647-9cb1-432e-9344-e0634bff21c4",
    "id_semester": "20211"
  },
  "record": {
    "jumlah_target_mahasiswa_baru": 11,
    "jumlah_pendaftar_ikut_seleksi": 22,
    "jumlah_pendaftar_lulus_seleksi": 32,
    "jumlah_daftar_ulang": 42,
    "jumlah_mengundurkan_diri": 51,
    "jumlah_minggu_pertemuan": 61,
    "tanggal_awal_perkuliahan": "2019-10-16",
    "tanggal_akhir_perkuliahan": "2019-10-16"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diproses"
}
```
