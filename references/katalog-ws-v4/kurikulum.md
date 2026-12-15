# Katalog WS Neo Feeder 4.x — Kurikulum & Mata Kuliah (27 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteKurikulum`

Menghapus data Kurikulum.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteKurikulum",
  "token": "token",
  "key": {
    "id_kurikulum": "80ef5a2b-feb2-4abe-8fdc-7bd77452cabb"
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

## `DeleteMataKuliah`

Menghapus data Mata Kuliah.  
Folder katalog: Kurikulum & Mata Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "DeleteMataKuliah",
  "token": "{TOKEN_ANDA}",
  "key": {}
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": []
}
```

## `DeleteSubstansiKuliah`

Menghapus data Substansi Kuliah.  
Folder katalog: Substansi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteSubstansiKuliah",
  "token": "token",
  "key": {
    "id_substansi": "9e633d9e-6d7c-4d7e-b611-5c0f02263bcd"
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

## `ExportDataMatkulProdi`

Mengekspor rekapitulasi data Data Matkul Prodi.  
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
  "act": "ExportDataMatkulProdi",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "1",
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

## `GetCountKurikulum`

Menghitung total baris data Kurikulum sesuai kriteria filter.  
Folder katalog: Kurikulum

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
  "act": "GetCountKurikulum",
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

## `GetCountMataKuliah`

Menghitung total baris data Mata Kuliah sesuai kriteria filter.  
Folder katalog: Mata Kuliah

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
  "act": "GetCountMataKuliah",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "0",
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

## `GetCountMatkulKurikulum`

Menghitung total baris data Matkul Kurikulum sesuai kriteria filter.  
Folder katalog: Mata Kuliah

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
  "act": "GetCountMatkulKurikulum",
  "token": "token",
  "order": "",
  "filter": "",
  "limit": "100",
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

## `GetCountSubstansi`

Menghitung total baris data Substansi sesuai kriteria filter.  
Folder katalog: Mata Kuliah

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
  "act": "GetCountSubstansi",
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

## `GetCountSubstansiKuliah`

Menghitung total baris data Substansi Kuliah sesuai kriteria filter.  
Folder katalog: Substansi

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
  "act": "GetCountSubstansiKuliah",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "0",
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

## `GetDetailKurikulum`

Mendapatkan rincian/detail data Kurikulum.  
Folder katalog: Kurikulum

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
  "act": "GetDetailKurikulum",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "",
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

## `GetDetailMataKuliah`

Mendapatkan rincian/detail data Mata Kuliah.  
Folder katalog: Mata Kuliah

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
  "act": "GetDetailMataKuliah",
  "token": "token",
  "filter": "",
  "order": "",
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

## `GetJenisSubstansi`

Mengambil data Jenis Substansi.  
Folder katalog: Referensi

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
  "act": "GetJenisSubstansi",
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

## `GetKurikulum`

Mengambil data Kurikulum.  
Folder katalog: Referensi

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
  "act": "GetKurikulum",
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

## `GetListKurikulum`

Mendapatkan daftar data Kurikulum dengan filter, limit, dan offset.  
Folder katalog: Kurikulum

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
  "act": "GetListKurikulum",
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

## `GetListMataKuliah`

Mendapatkan daftar data Mata Kuliah dengan filter, limit, dan offset.  
Folder katalog: Mata Kuliah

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
  "act": "GetListMataKuliah",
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

## `GetListSubstansiKuliah`

Mendapatkan daftar data Substansi Kuliah dengan filter, limit, dan offset.  
Folder katalog: Substansi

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
  "act": "GetListSubstansiKuliah",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "",
  "offset": ""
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

## `GetMataKuliah`

Mengambil data Mata Kuliah.  
Folder katalog: Mata Kuliah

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
  "act": "GetMataKuliah",
  "token": "token",
  "filter": "nama_mata_kuliah LIKE 'Kewarganegaraan%'",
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

## `GetMatkulKurikulum`

Mengambil data Matkul Kurikulum.  
Folder katalog: Mata Kuliah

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
  "act": "GetMatkulKurikulum",
  "token": "token",
  "filter": "",
  "order": "",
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

## `GetSubstansi`

Mengambil data Substansi.  
Folder katalog: Mata Kuliah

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
  "act": "GetSubstansi",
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

## `InsertKurikulum`

Menambahkan data baru untuk Kurikulum.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertKurikulum",
  "token": "token",
  "record": {
    "nama_kurikulum": "1234",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "id_semester": "20201",
    "jumlah_sks_lulus": "1",
    "jumlah_sks_wajib": "1",
    "jumlah_sks_pilihan": "0"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_kurikulum": "uuid-baru"
  }
}
```

## `InsertMataKuliah`

Menambahkan data baru untuk Mata Kuliah.  
Folder katalog: Mata Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertMataKuliah",
  "token": "token",
  "record": {
    "kode_mata_kuliah": "617161111",
    "nama_mata_kuliah": "coba22244",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "id_jenis_mata_kuliah": "A",
    "id_kelompok_mata_kuliah": "30",
    "sks_tatap_muka": "1",
    "sks_praktek": "0",
    "sks_praktek_lapangan": "0",
    "sks_simulasi": "0",
    "ada_sap": "",
    "ada_silabus": "",
    "ada_bahan_ajar": "",
    "ada_acara_praktek": "",
    "metode_kuliah": "",
    "ada_diktat": "",
    "tanggal_mulai_efektif": "",
    "tanggal_akhir_efektif": ""
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_matakuliah": "uuid-baru"
  }
}
```

## `InsertMatkulKurikulum`

Menambahkan data baru untuk Matkul Kurikulum.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertMatkulKurikulum",
  "token": "token",
  "record": {
    "id_kurikulum": "47b2ab0d-4192-43ce-82e2-3cf51a066b37",
    "id_matkul": "10c4f474-734f-427c-ad3b-7bac770b6adc",
    "semester": "1",
    "sks_mata_kuliah": "3",
    "sks_tatap_muka": "3",
    "sks_praktek": "0",
    "sks_praktek_lapangan": "0",
    "sks_simulasi": "0",
    "apakah_wajib": "1"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_matkulkurikulum": "uuid-baru"
  }
}
```

## `InsertSubstansiKuliah`

Menambahkan data baru untuk Substansi Kuliah.  
Folder katalog: Substansi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertSubstansiKuliah",
  "token": "token",
  "record": {
    "nama_substansi": "12324312",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "sks_mata_kuliah": "1",
    "sks_tatap_muka": "1",
    "sks_praktek": "0",
    "sks_praktek_lapangan": "0",
    "sks_simulasi": "0"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_substansikuliah": "uuid-baru"
  }
}
```

## `UpdateKurikulum`

Memperbarui / mengubah data Kurikulum.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateKurikulum",
  "token": "token",
  "record": {
    "nama_kurikulum": "12345",
    "id_prodi": "1a2b1141-2aec-4f5e-a626-b447c57ddde2",
    "id_semester": "20201",
    "jumlah_sks_lulus": "1",
    "jumlah_sks_wajib": "1",
    "jumlah_sks_pilihan": "0"
  },
  "key": {
    "id_kurikulum": "2fe993f0-2543-47a3-8b6d-3db846fcee7c"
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

## `UpdateMataKuliah`

Memperbarui / mengubah data Mata Kuliah.  
Folder katalog: Mata Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateMataKuliah",
  "token": "token",
  "record": {
    "kode_mata_kuliah": "coba 23'",
    "nama_mata_kuliah": "Tes234Ab\\'cd",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "id_jenis_mata_kuliah": "A",
    "id_kelompok_mata_kuliah": "30",
    "sks_tatap_muka": "1",
    "sks_praktek": "0",
    "sks_praktek_lapangan": "0",
    "sks_simulasi": "0",
    "ada_sap": "",
    "ada_silabus": "",
    "ada_bahan_ajar": "",
    "ada_acara_praktek": "",
    "ada_diktat": "",
    "tanggal_mulai_efektif": "",
    "tanggal_akhir_efektif": ""
  },
  "key": {
    "id_matkul": "a2f3e7f8-e84e-4de7-88a7-f5aa6fb170a4"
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

## `UpdateMatkulKurikulum`

Memperbarui / mengubah data Matkul Kurikulum.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateMatkulKurikulum",
  "token": "token",
  "key": {
    "id_kurikulum": "c0ab2360-dcfa-4c94-81ad-79ae3e2b7121",
    "id_matkul": "080c29fd-5167-4120-87e2-e0f2e8e8384d"
  },
  "record": {
    "semester": "2",
    "apakah_wajib": "1"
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

## `UpdateSubstansiKuliah`

Memperbarui / mengubah data Substansi Kuliah.  
Folder katalog: Substansi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateSubstansiKuliah",
  "token": "token",
  "record": {
    "nama_substansi": "123242",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "sks_mata_kuliah": "1",
    "sks_tatap_muka": "1",
    "sks_praktek": "0",
    "sks_praktek_lapangan": "0",
    "sks_simulasi": "0"
  },
  "key": {
    "id_substansi": "55679784-49d3-4426-a210-fadc0d8bead2"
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
