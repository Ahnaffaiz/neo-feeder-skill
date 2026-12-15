# Katalog WS Neo Feeder 4.x — Dosen & Pengajar (28 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteDosenPembimbing`

Menghapus data Dosen Pembimbing.  
Folder katalog: Dosen & Pengajar

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "DeleteDosenPembimbing",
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

## `DeleteDosenPengajarKelasKuliah`

Menghapus data Dosen Pengajar Kelas Kuliah.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteDosenPengajarKelasKuliah",
  "token": "token",
  "key": {
    "id_aktivitas_mengajar": "0bfd1dfb-6122-419e-a912-6058940e2b7c"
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

## `ExportDataMengajarDosen`

Mengekspor rekapitulasi data Data Mengajar Dosen.  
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
  "act": "ExportDataMengajarDosen",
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

## `ExportDataPenugasanDosen`

Mengekspor rekapitulasi data Data Penugasan Dosen.  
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
  "act": "ExportDataPenugasanDosen",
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

## `ExportDataPenugasanDosenProdi`

Mengekspor rekapitulasi data Data Penugasan Dosen Prodi.  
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
  "act": "ExportDataPenugasanDosenProdi",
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

## `GetAktivitasMengajarDosen`

Mengambil data Aktivitas Mengajar Dosen.  
Folder katalog: Dosen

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
  "act": "GetAktivitasMengajarDosen",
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

## `GetCountAktivitasMengajarDosen`

Menghitung total baris data Aktivitas Mengajar Dosen sesuai kriteria filter.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetCountAktivitasMengajarDosen",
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

## `GetCountDosen`

Menghitung total baris data Dosen sesuai kriteria filter.  
Folder katalog: Dosen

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
  "act": "GetCountDosen",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "",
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

## `GetCountDosenPembimbing`

Menghitung total baris data Dosen Pembimbing sesuai kriteria filter.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetCountDosenPembimbing",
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

## `GetCountDosenPengajarKelasKuliah`

Menghitung total baris data Dosen Pengajar Kelas Kuliah sesuai kriteria filter.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetCountDosenPengajarKelasKuliah",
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

## `GetCountPenugasanSemuaDosen`

Menghitung total baris data Penugasan Semua Dosen sesuai kriteria filter.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |

Contoh request:
```json
{
  "act": "GetCountPenugasanSemuaDosen",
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

## `GetDetailBiodataDosen`

Mendapatkan rincian/detail data Biodata Dosen.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa filter data dosen, misalnya id_dosen='...' |
| `order` | String (Optional) | Klausa pengurutan, misalnya nama_dosen asc |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetDetailBiodataDosen",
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
  "data": [
    {
      "id_dosen": "uuid-dosen",
      "nama_dosen": "Contoh Dosen"
    }
  ]
}
```

## `GetDetailPenugasanDosen`

Mendapatkan rincian/detail data Penugasan Dosen.  
Folder katalog: Dosen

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
  "act": "GetDetailPenugasanDosen",
  "token": "token",
  "filter": "id_registrasi_dosen='de1cb655-d48c-4763-b616-ba8048ea4ea3'",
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

## `GetDosenPembimbing`

Mengambil data Dosen Pembimbing.  
Folder katalog: Dosen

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
  "act": "GetDosenPembimbing",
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

## `GetDosenPengajarKelasKuliah`

Mengambil data Dosen Pengajar Kelas Kuliah.  
Folder katalog: Dosen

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
  "act": "GetDosenPengajarKelasKuliah",
  "token": "token",
  "filter": "nama_dosen like 'cilda%'",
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

## `GetListDosen`

Mendapatkan daftar data Dosen dengan filter, limit, dan offset.  
Folder katalog: Dosen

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
  "act": "GetListDosen",
  "token": "token",
  "filter": "",
  "order": "",
  "limit": "8",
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

## `GetListPenugasanDosen`

Mendapatkan daftar data Penugasan Dosen dengan filter, limit, dan offset.  
Folder katalog: Dosen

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
  "act": "GetListPenugasanDosen",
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

## `GetListPenugasanSemuaDosen`

Mendapatkan daftar data Penugasan Semua Dosen dengan filter, limit, dan offset.  
Folder katalog: Dosen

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
  "act": "GetListPenugasanSemuaDosen",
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

## `GetRekapJumlahDosen`

Mendapatkan data rekapitulasi Jumlah Dosen.  
Folder katalog: Rekap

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
  "act": "GetRekapJumlahDosen",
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

## `GetRiwayatFungsionalDosen`

Mengambil data Riwayat Fungsional Dosen.  
Folder katalog: Dosen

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
  "act": "GetRiwayatFungsionalDosen",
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

## `GetRiwayatPangkatDosen`

Mengambil data Riwayat Pangkat Dosen.  
Folder katalog: Dosen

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
  "act": "GetRiwayatPangkatDosen",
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

## `GetRiwayatPendidikanDosen`

Mengambil data Riwayat Pendidikan Dosen.  
Folder katalog: Dosen & Pengajar

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "GetRiwayatPendidikanDosen",
  "token": "{TOKEN_ANDA}",
  "filter": "",
  "limit": 10,
  "offset": 0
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

## `GetRiwayatPenelitianDosen`

Mengambil data Riwayat Penelitian Dosen.  
Folder katalog: Dosen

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
  "act": "GetRiwayatPenelitianDosen",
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

## `GetRiwayatSertifikasiDosen`

Mengambil data Riwayat Sertifikasi Dosen.  
Folder katalog: Dosen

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
  "act": "GetRiwayatSertifikasiDosen",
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

## `InsertDosenPembimbing`

Menambahkan data baru untuk Dosen Pembimbing.  
Folder katalog: Dosen & Pengajar

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "InsertDosenPembimbing",
  "token": "{TOKEN_ANDA}",
  "record": {}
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

## `InsertDosenPengajarKelasKuliah`

Menambahkan data baru untuk Dosen Pengajar Kelas Kuliah.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertDosenPengajarKelasKuliah",
  "token": "token",
  "record": {
    "id_registrasi_dosen": "ace8bf01-ce70-4b90-be05-55a6f0a4da56",
    "id_kelas_kuliah": "b3d2affb-da36-4d2f-8c5c-9661846d9b9d",
    "id_substansi": null,
    "sks_substansi_total": 2,
    "sks_tm_subst": 2,
    "sks_prak_subst": 3,
    "sks_prak_lap_subst": 4,
    "sks_sim_subst": 2,
    "rencana_minggu_pertemuan": 1,
    "realisasi_minggu_pertemuan": 2,
    "id_jenis_evaluasi": 1
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_dosenpengajarkelaskuliah": "uuid-baru"
  }
}
```

## `RestoreAjarDosen`

Memulihkan / mengembalikan data terhapus untuk Ajar Dosen.  
Folder katalog: Dosen & Pengajar

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "RestoreAjarDosen",
  "token": "{TOKEN_ANDA}"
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

## `UpdateDosenPengajarKelasKuliah`

Memperbarui / mengubah data Dosen Pengajar Kelas Kuliah.  
Folder katalog: Dosen

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateDosenPengajarKelasKuliah",
  "token": "token",
  "key": {
    "id_aktivitas_mengajar": "0bfd1dfb-6122-419e-a912-6058940e2b7c"
  },
  "record": {
    "id_registrasi_dosen": "6038a5a9-b5a2-45b9-aaab-bf54a5694263",
    "id_kelas_kuliah": "7094642e-6951-448e-a8ec-9484120e5188",
    "id_substansi": null,
    "sks_substansi_total": 5,
    "sks_tm_subst": 2,
    "sks_prak_subst": 3,
    "sks_prak_lap_subst": 4,
    "sks_sim_subst": 2,
    "rencana_minggu_pertemuan": 1,
    "realisasi_minggu_pertemuan": 2,
    "id_jenis_evaluasi": 1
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
