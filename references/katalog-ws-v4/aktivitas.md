# Katalog WS Neo Feeder 4.x — Aktivitas & MBKM (6 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteAnggotaAktivitasKampusMerdeka`

Menghapus data Anggota Aktivitas Kampus Merdeka.  
Folder katalog: Konversi Kampus Merdeka

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteAnggotaAktivitasKampusMerdeka",
  "token": "token",
  "key": {
    "id_anggota": "1e7d1b15-abf6-42c6-a633-e627937cedc4"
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

## `DeleteKonversiKampusMerdeka`

Menghapus data Konversi Kampus Merdeka.  
Folder katalog: Konversi Kampus Merdeka

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteKonversiKampusMerdeka",
  "token": "token",
  "key": {
    "id_konversi_aktivitas": "e152dafb-93c7-4bc7-a2f8-04d0665efd41"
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

## `GetCountKonversiKampusMerdeka`

Menghitung total baris data Konversi Kampus Merdeka sesuai kriteria filter.  
Folder katalog: Konversi Kampus Merdeka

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
  "act": "GetCountKonversiKampusMerdeka",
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

## `GetListKonversiKampusMerdeka`

Mendapatkan daftar data Konversi Kampus Merdeka dengan filter, limit, dan offset.  
Folder katalog: Konversi Kampus Merdeka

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
  "act": "GetListKonversiKampusMerdeka",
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

## `InsertKonversiKampusMerdeka`

Menambahkan data baru untuk Konversi Kampus Merdeka.  
Folder katalog: Konversi Kampus Merdeka

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertKonversiKampusMerdeka",
  "token": "token",
  "record": {
    "id_semester": "20211",
    "id_matkul": "c889485e-6621-4795-a084-c38c805bec8a",
    "id_anggota": "eb322a2b-97e9-4bb9-afaa-e348d027067a",
    "id_aktivitas": "1c05f4ec-1573-471c-acc9-5f4e570273ca",
    "sks_mata_kuliah": "5.00",
    "nilai_angka": "22.0",
    "nilai_indeks": "3.30",
    "nilai_huruf": "B+ "
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_konversikampusmerdeka": "uuid-baru"
  }
}
```

## `UpdateKonversiKampusMerdeka`

Memperbarui / mengubah data Konversi Kampus Merdeka.  
Folder katalog: Konversi Kampus Merdeka

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateKonversiKampusMerdeka",
  "token": "token",
  "record": {
    "id_semester": "20211",
    "id_matkul": "c889485e-6621-4795-a084-c38c805bec8a",
    "id_anggota": "eb322a2b-97e9-4bb9-afaa-e348d027067a",
    "id_aktivitas": "1c05f4ec-1573-471c-acc9-5f4e570273ca",
    "sks_mata_kuliah": "5.00",
    "nilai_angka": "22.0",
    "nilai_indeks": "3.30",
    "nilai_huruf": "B+ "
  },
  "key": {
    "id_konversi_aktivitas": "e152dafb-93c7-4bc7-a2f8-04d0665efd41"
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
