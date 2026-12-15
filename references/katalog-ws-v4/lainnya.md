# Katalog WS Neo Feeder 4.x — Lainnya (8 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteRencanaPembelajaran`

Menghapus data Rencana Pembelajaran.  
Folder katalog: Rencana Pembelajaran

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteRencanaPembelajaran",
  "token": "token",
  "key": {
    "id_rencana_ajar": "7ff7d54b-8651-43c8-bbe7-a2eacaa5e5c8"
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

## `GetCountRencanaPembelajaran`

Menghitung total baris data Rencana Pembelajaran sesuai kriteria filter.  
Folder katalog: Rencana Pembelajaran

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
  "act": "GetCountRencanaPembelajaran",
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

## `GetDataTerhapus`

Mengambil data Data Terhapus.  
Folder katalog: Lainnya & Utilitas

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "GetDataTerhapus",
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

## `GetJenisPrestasi`

Mengambil data Jenis Prestasi.  
Folder katalog: Lainnya & Utilitas

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "GetJenisPrestasi",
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

## `GetListDaftarLampau`

Mendapatkan daftar data Daftar Lampau dengan filter, limit, dan offset.  
Folder katalog: Periode Lampau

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
  "act": "GetListDaftarLampau",
  "token": "toke",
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

## `GetListRencanaPembelajaran`

Mendapatkan daftar data Rencana Pembelajaran dengan filter, limit, dan offset.  
Folder katalog: Rencana Pembelajaran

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
  "act": "GetListRencanaPembelajaran",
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

## `InsertRencanaPembelajaran`

Menambahkan data baru untuk Rencana Pembelajaran.  
Folder katalog: Rencana Pembelajaran

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertRencanaPembelajaran",
  "token": "token",
  "record": {
    "id_matkul": "1f9104c5-4600-4718-9106-d5f74443a5c9",
    "pertemuan": 5,
    "materi_indonesia": "Peluit",
    "materi_inggris": "1997/07/25"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_rencanapembelajaran": "uuid-baru"
  }
}
```

## `UpdateRencanaPembelajaran`

Memperbarui / mengubah data Rencana Pembelajaran.  
Folder katalog: Rencana Pembelajaran

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateRencanaPembelajaran",
  "token": "token",
  "key": {
    "id_rencana_ajar": "7ff7d54b-8651-43c8-bbe7-a2eacaa5e5c8"
  },
  "record": {
    "id_matkul": "1f9104c5-4600-4718-9106-d5f74443a5c9",
    "pertemuan": 4,
    "materi_indonesia": "Peluitz",
    "materi_inggris": "1997/07/25"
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
