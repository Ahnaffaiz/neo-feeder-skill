# Katalog WS Neo Feeder 4.x — Nilai & Evaluasi (13 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteRencanaEvaluasi`

Melakukan soft delete data Rencana Evaluasi. Enam komponen dasar wajib dipertahankan; penghapusan hanya diperbolehkan ketika jumlah data lebih dari 6 dan komponen yang dipilih merupakan data tambahan/duplikat.  
Folder katalog: Rencana Evaluasi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer rencana evaluasi tambahan/duplikat. Enam komponen dasar tidak dapat dihapus. |

Contoh request:
```json
{
  "act": "DeleteRencanaEvaluasi",
  "token": "token",
  "key": {
    "id_rencana_evaluasi": "dfa5a06a-3756-40a6-aab1-143bd17e34e8"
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

## `DeleteSkalaNilaiProdi`

Menghapus data Skala Nilai Prodi.  
Folder katalog: Nilai & Evaluasi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "DeleteSkalaNilaiProdi",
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

## `GetCountRencanaEvaluasi`

Menghitung total baris data Rencana Evaluasi sesuai kriteria filter.  
Folder katalog: Rencana Evaluasi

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
  "act": "GetCountRencanaEvaluasi",
  "token": "token",
  "filter": "",
  "order": "",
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

## `GetCountSkalaNilaiProdi`

Menghitung total baris data Skala Nilai Prodi sesuai kriteria filter.  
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
  "act": "GetCountSkalaNilaiProdi",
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

## `GetDetailSkalaNilaiProdi`

Mendapatkan rincian/detail data Skala Nilai Prodi.  
Folder katalog: Nilai & Evaluasi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "GetDetailSkalaNilaiProdi",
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

## `GetJenisEvaluasi`

Mengambil data Jenis Evaluasi.  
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
  "act": "GetJenisEvaluasi",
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

## `GetListRencanaEvaluasi`

Mendapatkan daftar data Rencana Evaluasi dengan filter, limit, dan offset.  
Folder katalog: Rencana Evaluasi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `order` | String (Optional) | Klausa ORDER BY SQL (misal: nama asc) |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetListRencanaEvaluasi",
  "token": "token",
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

## `GetListSkalaNilaiProdi`

Mendapatkan daftar data Skala Nilai Prodi dengan filter, limit, dan offset.  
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
  "act": "GetListSkalaNilaiProdi",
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

## `GetPerhitunganSKS`

Mengambil data Perhitungan S K S.  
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
  "act": "GetPerhitunganSKS",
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

## `InsertRencanaEvaluasi`

Menambahkan data baru untuk Rencana Evaluasi.  
Folder katalog: Rencana Evaluasi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertRencanaEvaluasi",
  "token": "token",
  "record": {
    "id_jenis_evaluasi": "2",
    "id_matkul": "10c4f474-734f-427c-ad3b-7bac770b6adc",
    "nama_evaluasi": "TGS",
    "deskripsi_indonesia": "",
    "deskripsi_inggris": "",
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
    "id_rencanaevaluasi": "uuid-baru"
  }
}
```

## `InsertSkalaNilaiProdi`

Menambahkan data baru untuk Skala Nilai Prodi.  
Folder katalog: Nilai

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertSkalaNilaiProdi",
  "token": "token",
  "record": {
    "id_prodi": "cb901f67-212a-4c82-bbd6-3d7e3db0c398",
    "nilai_huruf": "20211",
    "nilai_indeks": "s2s3",
    "bobot_minimum": "2",
    "bobot_maksimum": "2",
    "tanggal_mulai_efektif": "2019-09-16",
    "tanggal_akhir_efektif": "2019-10-16"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_skalanilaiprodi": "uuid-baru"
  }
}
```

## `UpdateRencanaEvaluasi`

Memperbarui data Rencana Evaluasi. Bobot dan deskripsi enam komponen dasar dapat diubah, tetapi identitas jenis/nama komponen dasar tidak dapat diganti. Perubahan identitas hanya diperbolehkan untuk data tambahan/duplikat ketika jumlah data lebih dari 6.  
Folder katalog: Rencana Evaluasi

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan diupdate. Identitas jenis/nama enam komponen dasar wajib dipertahankan. |
| `key` | Object (Required) | Object kunci primer Rencana Evaluasi yang akan diupdate |

Contoh request:
```json
{
  "act": "UpdateRencanaEvaluasi",
  "token": "token",
  "record": {
    "id_jenis_evaluasi": "4",
    "id_matkul": "10c4f474-734f-427c-ad3b-7bac770b6adc",
    "nama_evaluasi": "SSSS",
    "deskripsi_indonesia": "AAAA",
    "deskripsi_inggris": "SSSS",
    "nomor_urut": "1",
    "bobot_evaluasi": "80"
  },
  "key": {
    "id_rencana_evaluasi": "3aee7d55-af81-4dfe-b43b-25b66f64ad04"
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

## `UpdateSkalaNilaiProdi`

Memperbarui / mengubah data Skala Nilai Prodi.  
Folder katalog: Nilai

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateSkalaNilaiProdi",
  "token": "token",
  "key": {
    "id_bobot_nilai": "c43ce2c8-97a7-4e34-8502-db986b619ffc"
  },
  "record": {
    "id_prodi": "9c0d4638-e12e-437a-a9b0-54f43f9dbf58",
    "nilai_huruf": "A",
    "nilai_indeks": "2",
    "bobot_minimum": "60",
    "bobot_maksimum": "70",
    "tanggal_mulai_efektif": "2019-09-16",
    "tanggal_akhir_efektif": "2019-10-16"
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
