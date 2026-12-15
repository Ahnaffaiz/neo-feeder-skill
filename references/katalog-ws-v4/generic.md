# Katalog WS Neo Feeder 4.x — Generic CRUD (tidak tampil di katalog UI) (6 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteRecord`

Menghapus 1 baris data pada tabel tertentu berdasarkan key.  
Folder katalog: Generic CRUD

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |
| `table` | String (Required) | Nama tabel |
| `key` | Object (Required) | Kunci identifikasi baris yang akan dihapus |

Contoh request:
```json
{
  "act": "DeleteRecord",
  "token": "{TOKEN_ANDA}",
  "table": "bobot_nilai",
  "key": {
    "id_bobot_nilai": "uuid-1"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil dihapus"
}
```

## `GetCountRecordset`

Menghitung jumlah total baris recordset pada tabel berdasarkan filter.  
Folder katalog: Generic CRUD

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |
| `table` | String (Required) | Nama tabel |
| `filter` | String (Optional) | Klausa WHERE |

Contoh request:
```json
{
  "act": "GetCountRecordset",
  "token": "{TOKEN_ANDA}",
  "table": "mahasiswa",
  "filter": "jenis_kelamin='L'"
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": 1250
}
```

## `GetRecord`

Mendapatkan tepat 1 baris data tunggal dari tabel tertentu dengan filter kondisi.  
Folder katalog: Generic CRUD

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |
| `table` | String (Required) | Nama tabel |
| `filter` | String (Required) | Filter identifikasi |

Contoh request:
```json
{
  "act": "GetRecord",
  "token": "{TOKEN_ANDA}",
  "table": "satuan_pendidikan",
  "filter": "npsn='001001'"
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_sp": "uuid-sp",
    "nama_satuan_pendidikan": "Universitas Contoh"
  }
}
```

## `GetRecordset`

Mendapatkan sekumpulan baris recordset dari tabel dengan filter, ordering, limit, dan offset.  
Folder katalog: Generic CRUD

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |
| `table` | String (Required) | Nama tabel |
| `filter` | String (Optional) | Klausa WHERE |
| `order` | String (Optional) | Klausa ORDER BY |
| `limit` | Integer (Optional) | Jumlah maksimal record |
| `offset` | Integer (Optional) | Offset record |

Contoh request:
```json
{
  "act": "GetRecordset",
  "token": "{TOKEN_ANDA}",
  "table": "mata_kuliah",
  "filter": "sks_mata_kuliah >= 3",
  "order": "nama_mata_kuliah asc",
  "limit": 10,
  "offset": 0
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": [
    {
      "id_matkul": "uuid-1",
      "nama_mata_kuliah": "Algoritma"
    }
  ]
}
```

## `InsertRecord`

Menyisipkan (insert) 1 baris data baru ke tabel tertentu.  
Folder katalog: Generic CRUD

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |
| `table` | String (Required) | Nama tabel |
| `record` | Object (Required) | Object data baris baru |

Contoh request:
```json
{
  "act": "InsertRecord",
  "token": "{TOKEN_ANDA}",
  "table": "bobot_nilai",
  "record": {
    "nilai_huruf": "A",
    "bobot_nilai_min": 85,
    "bobot_nilai_maks": 100
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id": "uuid-baru"
  }
}
```

## `UpdateRecord`

Memperbarui (update) data pada tabel tertentu berdasarkan key pencocokan.  
Folder katalog: Generic CRUD

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |
| `table` | String (Required) | Nama tabel |
| `key` | Object (Required) | Kunci identifikasi baris |
| `record` | Object (Required) | Kolom-kolom yang ingin diupdate |

Contoh request:
```json
{
  "act": "UpdateRecord",
  "token": "{TOKEN_ANDA}",
  "table": "bobot_nilai",
  "key": {
    "id_bobot_nilai": "uuid-1"
  },
  "record": {
    "bobot_nilai_min": 80
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": "Data berhasil diubah"
}
```
