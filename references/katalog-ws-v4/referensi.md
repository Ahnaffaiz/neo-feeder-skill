# Katalog WS Neo Feeder 4.x — Data Referensi / Master (35 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `GetAgama`

Mengambil data Agama.  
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
  "act": "GetAgama",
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

## `GetAlatTransportasi`

Mengambil data Alat Transportasi.  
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
  "act": "GetAlatTransportasi",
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

## `GetAllProdi`

Mengambil data All Prodi.  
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
  "act": "GetAllProdi",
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

## `GetBentukPendidikan`

Mengambil data Bentuk Pendidikan.  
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
  "act": "GetBentukPendidikan",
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

## `GetCountPerguruanTinggi`

Menghitung total baris data Perguruan Tinggi sesuai kriteria filter.  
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
  "act": "GetCountPerguruanTinggi",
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

## `GetCountProdi`

Menghitung total baris data Prodi sesuai kriteria filter.  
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
  "act": "GetCountProdi",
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

## `GetFakultas`

Mengambil data Fakultas.  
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
  "act": "GetFakultas",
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

## `GetIkatanKerjaSdm`

Mengambil data Ikatan Kerja Sdm.  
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
  "act": "GetIkatanKerjaSdm",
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

## `GetJabfung`

Mengambil data Jabfung.  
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
  "act": "GetJabfung",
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

## `GetJalurMasuk`

Mengambil data Jalur Masuk.  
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
  "act": "GetJalurMasuk",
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

## `GetJenisKeluar`

Mengambil data Jenis Keluar.  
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
  "act": "GetJenisKeluar",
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

## `GetJenisPendaftaran`

Mengambil data Jenis Pendaftaran.  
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
  "act": "GetJenisPendaftaran",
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

## `GetJenisSMS`

Mengambil data Jenis S M S.  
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
  "act": "GetJenisSMS",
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

## `GetJenisSertifikasi`

Mengambil data Jenis Sertifikasi.  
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
  "act": "GetJenisSertifikasi",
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

## `GetJenisTinggal`

Mengambil data Jenis Tinggal.  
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
  "act": "GetJenisTinggal",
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

## `GetJenjangPendidikan`

Mengambil data Jenjang Pendidikan.  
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
  "act": "GetJenjangPendidikan",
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

## `GetKategoriKegiatan`

Mengambil data Kategori Kegiatan.  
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
  "act": "GetKategoriKegiatan",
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

## `GetKebutuhanKhusus`

Mengambil data Kebutuhan Khusus.  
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
  "act": "GetKebutuhanKhusus",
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

## `GetLembagaPengangkat`

Mengambil data Lembaga Pengangkat.  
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
  "act": "GetLembagaPengangkat",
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

## `GetLevelWilayah`

Mengambil data Level Wilayah.  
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
  "act": "GetLevelWilayah",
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

## `GetListBidangMinat`

Mendapatkan daftar data Bidang Minat dengan filter, limit, dan offset.  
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

## `GetNegara`

Mengambil data Negara.  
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
  "act": "GetNegara",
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

## `GetPangkatGolongan`

Mengambil data Pangkat Golongan.  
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
  "act": "GetPangkatGolongan",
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

## `GetPekerjaan`

Mengambil data Pekerjaan.  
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
  "act": "GetPekerjaan",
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

## `GetPembiayaan`

Mengambil data Pembiayaan.  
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
  "act": "GetPembiayaan",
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

## `GetPenghasilan`

Mengambil data Penghasilan.  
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
  "act": "GetPenghasilan",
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

## `GetPeriode`

Mengambil data Periode.  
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
  "act": "GetPeriode",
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

## `GetPeriodeLampau`

Mengambil data Periode Lampau.  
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
  "act": "GetPeriodeLampau",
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

## `GetProdi`

Mengambil data Prodi.  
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
  "act": "GetProdi",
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

## `GetSemester`

Mengambil data Semester.  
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
  "act": "GetSemester",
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

## `GetStatusKeaktifanPegawai`

Mengambil data Status Keaktifan Pegawai.  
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
  "act": "GetStatusKeaktifanPegawai",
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

## `GetStatusKepegawaian`

Mengambil data Status Kepegawaian.  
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
  "act": "GetStatusKepegawaian",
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

## `GetTahunAjaran`

Mengambil data Tahun Ajaran.  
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
  "act": "GetTahunAjaran",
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

## `GetTingkatPrestasi`

Mengambil data Tingkat Prestasi.  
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
  "act": "GetTingkatPrestasi",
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

## `GetWilayah`

Mengambil data Wilayah.  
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
  "act": "GetWilayah",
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
