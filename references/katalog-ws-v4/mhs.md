# Katalog WS Neo Feeder 4.x — Mahasiswa (87 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `DeleteAktivitasMahasiswa`

Menghapus data Aktivitas Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteAktivitasMahasiswa",
  "token": "token",
  "key": {
    "id_aktivitas": "6efb61d1-3f55-4dc2-aa58-28060658c571",
    "id_prodi": "a6666888-f614-4a1a-83f2-7773e6ffdf4b",
    "id_semester": "20212"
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

## `DeleteAnggotaAktivitasMahasiswa`

Menghapus data Anggota Aktivitas Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteAnggotaAktivitasMahasiswa",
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

## `DeleteBimbingMahasiswa`

Menghapus data Bimbing Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteBimbingMahasiswa",
  "token": "token",
  "key": {
    "id_bimbing_mahasiswa": "691da258-a453-4b47-867d-cda3c11672ee"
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

## `DeleteBiodataMahasiswa`

Menghapus data Biodata Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteBiodataMahasiswa",
  "token": "token",
  "key": {
    "id_mahasiswa": "09b423c1-2822-482d-be0d-b004273cfc24"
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

## `DeleteMahasiswaLulusDO`

Menghapus data Mahasiswa Lulus D O.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteMahasiswaLulusDO",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "dec87645-cdd8-4021-bf00-e8b7b61264b4"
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

## `DeleteNilaiTransferPendidikanMahasiswa`

Menghapus data Nilai Transfer Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteNilaiTransferPendidikanMahasiswa",
  "token": "token",
  "key": {
    "id_transfer": "5cb8525d-e0fd-4fdf-a695-af0579f3d0f4"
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

## `DeletePerkuliahanMahasiswa`

Menghapus data Perkuliahan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeletePerkuliahanMahasiswa",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "df1ae3c5-ad8f-45ca-8259-46b61e0a8757",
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

## `DeletePrestasiMahasiswa`

Menghapus data Prestasi Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeletePrestasiMahasiswa",
  "token": "token",
  "key": {
    "id_prestasi": "5c469fca-7a1f-42d3-8736-03ab0bf87421"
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

## `DeleteRiwayatPendidikanMahasiswa`

Menghapus data Riwayat Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteRiwayatPendidikanMahasiswa",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "b234f5d8-9e76-4015-865a-c6d080a8f67c"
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

## `DeleteTranskripMahasiswa`

Menghapus data Transkrip Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteTranskripMahasiswa",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "e8eebd63-22d0-4043-8e58-86a529f8c2b0",
    "id_matkul": "d51e44a6-4c3f-4ac2-9e03-ab9548cb2c07"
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

## `DeleteUjiMahasiswa`

Menghapus data Uji Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "DeleteUjiMahasiswa",
  "token": "token",
  "key": {
    "id_uji": "64cc112a-bed0-44d7-9fec-05af70ddab89"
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

## `DetailBiodataDosen`

Mendapatkan rincian/detail data Biodata Dosen.  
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
  "act": "DetailBiodataDosen",
  "token": "token",
  "filter": "nama_ibu_kandung = ' '",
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

## `ExportDataMahasiswa`

Mengekspor rekapitulasi data Data Mahasiswa.  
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
  "act": "ExportDataMahasiswa",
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

## `ExportDataMahasiswaKRS`

Mengekspor rekapitulasi data Data Mahasiswa K R S.  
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
  "act": "ExportDataMahasiswaKRS",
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

## `ExportDataMahasiswaLulus`

Mengekspor rekapitulasi data Data Mahasiswa Lulus.  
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
  "act": "ExportDataMahasiswaLulus",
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

## `ExportDataNilaiTransfer`

Mengekspor rekapitulasi data Data Nilai Transfer.  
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
  "act": "ExportDataNilaiTransfer",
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

## `GetAktivitasKuliahMahasiswa`

Mengambil data Aktivitas Kuliah Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetAktivitasKuliahMahasiswa",
  "token": "token",
  "filter": "id_semester = '20201'",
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

## `GetBiodataMahasiswa`

Mengambil data Biodata Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetBiodataMahasiswa",
  "token": "token",
  "filter": "nama_ibu_kandung like '-%'",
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

## `GetCountAktivitasMahasiswa`

Menghitung total baris data Aktivitas Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountAktivitasMahasiswa",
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

## `GetCountBiodataMahasiswa`

Menghitung total baris data Biodata Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountBiodataMahasiswa",
  "token": "token",
  "filter": "nama_ibu_kandung like 'sum%'",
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

## `GetCountMahasiswa`

Menghitung total baris data Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountMahasiswa",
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

## `GetCountMahasiswaBimbinganDosen`

Menghitung total baris data Mahasiswa Bimbingan Dosen sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountMahasiswaBimbinganDosen",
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

## `GetCountMahasiswaLulusDO`

Menghitung total baris data Mahasiswa Lulus D O sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountMahasiswaLulusDO",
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

## `GetCountNilaiTransferPendidikanMahasiswa`

Menghitung total baris data Nilai Transfer Pendidikan Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountNilaiTransferPendidikanMahasiswa",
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

## `GetCountPerkuliahanMahasiswa`

Menghitung total baris data Perkuliahan Mahasiswa sesuai kriteria filter.  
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
  "act": "GetCountPerkuliahanMahasiswa",
  "token": "token",
  "order": "",
  "filter": "",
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

## `GetCountPrestasiMahasiswa`

Menghitung total baris data Prestasi Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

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
  "act": "GetCountPrestasiMahasiswa",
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

## `GetCountRiwayatNilaiMahasiswa`

Menghitung total baris data Riwayat Nilai Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |

Contoh request:
```json
{
  "act": "GetCountRiwayatNilaiMahasiswa",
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

## `GetCountRiwayatPendidikanMahasiswa`

Menghitung total baris data Riwayat Pendidikan Mahasiswa sesuai kriteria filter.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Klausa WHERE SQL (misal: id_prodi='...') |

Contoh request:
```json
{
  "act": "GetCountRiwayatPendidikanMahasiswa",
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

## `GetDataLengkapMahasiswaProdi`

Mengambil data Data Lengkap Mahasiswa Prodi.  
Folder katalog: Mahasiswa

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
  "act": "GetDataLengkapMahasiswaProdi",
  "token": "token",
  "filter": "nama_ibu_kandung like 'SUMINI%'",
  "order": "",
  "limit": "2",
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

## `GetDetailMahasiswaLulusDO`

Mendapatkan rincian/detail data Mahasiswa Lulus D O.  
Folder katalog: Mahasiswa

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
  "act": "GetDetailMahasiswaLulusDO",
  "token": "token",
  "filter": "id_registrasi_mahasiswa = '00b65aa7-226d-474f-a426-357eac42c222'",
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

## `GetDetailPerkuliahanMahasiswa`

Mendapatkan rincian/detail data Perkuliahan Mahasiswa.  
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
  "act": "GetDetailPerkuliahanMahasiswa",
  "token": "token",
  "filter": "id_registrasi_mahasiswa='01f42fa8-ad8b-4439-9fcc-6fc75b270475'",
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

## `GetJenisAktivitasMahasiswa`

Mengambil data Jenis Aktivitas Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetJenisAktivitasMahasiswa",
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

## `GetKRSMahasiswa`

Mengambil data K R S Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetKRSMahasiswa",
  "token": "token",
  "filter": "nama_program_studi like 'S1%'",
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

## `GetListAktivitasMBKMFlagship`

Mendapatkan daftar data Aktivitas M B K M Flagship dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListAktivitasMBKMFlagship",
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

## `GetListAktivitasMahasiswa`

Mendapatkan daftar data Aktivitas Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListAktivitasMahasiswa",
  "token": "token",
  "filter": "id_aktivitas = '6efb61d1-3f55-4dc2-aa58-28060658c571'",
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

## `GetListAnggotaAktivitasMahasiswa`

Mendapatkan daftar data Anggota Aktivitas Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListAnggotaAktivitasMahasiswa",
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

## `GetListBimbingMahasiswa`

Mendapatkan daftar data Bimbing Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListBimbingMahasiswa",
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

## `GetListMahasiswa`

Mendapatkan daftar data Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListMahasiswa",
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

## `GetListMahasiswaLulusDO`

Mendapatkan daftar data Mahasiswa Lulus D O dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListMahasiswaLulusDO",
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

## `GetListPerkuliahanMahasiswa`

Mendapatkan daftar data Perkuliahan Mahasiswa dengan filter, limit, dan offset.  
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
  "act": "GetListPerkuliahanMahasiswa",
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

## `GetListPerubahanRiwayatPendidikan`

Mendapatkan daftar data Perubahan Riwayat Pendidikan dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListPerubahanRiwayatPendidikan",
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

## `GetListPrestasiMahasiswa`

Mendapatkan daftar data Prestasi Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListPrestasiMahasiswa",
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

## `GetListRiwayatPendidikanMahasiswa`

Mendapatkan daftar data Riwayat Pendidikan Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListRiwayatPendidikanMahasiswa",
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

## `GetListUjiMahasiswa`

Mendapatkan daftar data Uji Mahasiswa dengan filter, limit, dan offset.  
Folder katalog: Mahasiswa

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
  "act": "GetListUjiMahasiswa",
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

## `GetMahasiswaBimbinganDosen`

Mengambil data Mahasiswa Bimbingan Dosen.  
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
  "act": "GetMahasiswaBimbinganDosen",
  "token": "token",
  "filter": "judul like 'Pengangkatan Dosen %'",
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

## `GetMonitoringAkademikList`

Mengambil daftar mahasiswa pada satu kategori monitoring akademik dengan pencarian dan pagination.  
Folder katalog: Monitoring Akademik

> Catatan katalog: Panggil setelah fungsi ringkasan. Gunakan limit dan offset untuk berpindah halaman; urutan tetap berdasarkan nama mahasiswa.

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken; perguruan tinggi ditentukan otomatis dari token |
| `filter.id_smt` | String (Required) | ID semester lima digit, misalnya 20252 |
| `filter.kategori` | String (Optional) | habis, kritis, waspada, atau belum_akm; default habis |
| `filter.pencarian` | String (Optional) | Mencari NIM, nama mahasiswa, atau program studi; maksimal 100 karakter |
| `limit` | Integer (Optional) | Jumlah data per permintaan; default 10 dan maksimal 100 |
| `offset` | Integer (Optional) | Posisi awal data; default 0 |

Contoh request:
```json
{
  "act": "GetMonitoringAkademikList",
  "token": "token",
  "filter": {
    "id_smt": "20252",
    "kategori": "belum_akm",
    "pencarian": ""
  },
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
      "id_reg_pd": "00000000-0000-0000-0000-000000000000",
      "id_pd": "00000000-0000-0000-0000-000000000000",
      "nim": "2301010001",
      "nm_pd": "MAHASISWA CONTOH",
      "prodi": "S1 Kedokteran",
      "mulai_smt": "20231"
    }
  ],
  "meta": {
    "total": 4330,
    "limit": 10,
    "offset": 0
  }
}
```

## `GetMonitoringAkademikSummary`

Mengambil ringkasan mahasiswa yang masa studinya habis, kritis, waspada, atau belum memiliki AKM pada semester tertentu.  
Folder katalog: Monitoring Akademik

> Catatan katalog: Panggil satu kali saat semester dipilih untuk mengisi empat kartu ringkasan. Hasil memakai cache server dan dapat berisi snapshot terakhir ketika pembaruan berjalan.

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken; perguruan tinggi ditentukan otomatis dari token |
| `filter.id_smt` | String (Required) | ID semester lima digit, misalnya 20252 |

Contoh request:
```json
{
  "act": "GetMonitoringAkademikSummary",
  "token": "token",
  "filter": {
    "id_smt": "20252"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_smt": "20252",
    "habis": 527,
    "kritis": 1038,
    "waspada": 2094,
    "belum_akm": 4330,
    "generated_at": "2026-09-09T08:10:00.000Z",
    "generated_ms": 836,
    "cached": true,
    "refreshing": false
  }
}
```

## `GetNilaiTransferPendidikanMahasiswa`

Mengambil data Nilai Transfer Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetNilaiTransferPendidikanMahasiswa",
  "token": "token",
  "filter": "nama_mahasiswa like 'risky%'",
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

## `GetRekapIPSMahasiswa`

Mendapatkan data rekapitulasi I P S Mahasiswa.  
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
  "act": "GetRekapIPSMahasiswa",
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

## `GetRekapJumlahMahasiswa`

Mendapatkan data rekapitulasi Jumlah Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetRekapJumlahMahasiswa",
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

## `GetRekapKHSMahasiswa`

Mendapatkan data rekapitulasi K H S Mahasiswa.  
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
  "act": "GetRekapKHSMahasiswa",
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

## `GetRekapKRSMahasiswa`

Mendapatkan data rekapitulasi K R S Mahasiswa.  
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
  "act": "GetRekapKRSMahasiswa",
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

## `GetRiwayatNilaiMahasiswa`

Mengambil data Riwayat Nilai Mahasiswa.  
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
  "act": "GetRiwayatNilaiMahasiswa",
  "token": "token",
  "filter": "nama_mata_kuliah like 'hukum%'",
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

## `GetRiwayatNilaiMahasiswaKomponenEvaluasi`

Mengambil data Riwayat Nilai Mahasiswa Komponen Evaluasi.  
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
  "act": "GetRiwayatNilaiMahasiswaKomponenEvaluasi",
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

## `GetStatusMahasiswa`

Mengambil data Status Mahasiswa.  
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
  "act": "GetStatusMahasiswa",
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

## `GetTranskripMahasiswa`

Mengambil data Transkrip Mahasiswa.  
Folder katalog: Mahasiswa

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
  "act": "GetTranskripMahasiswa",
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

## `HitungTranskripAngkatan`

Fungsi webservice untuk Hitung Transkrip Angkatan.  
Folder katalog: Mata Kuliah

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "HitungTranskripAngkatan",
  "token": "",
  "key": {
    "angkatan": "2019",
    "id_prodi": "6173c9ff-28a0-45ee-aa94-39f8b0ff3732"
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

## `InsertAktivitasMBKMFlagship`

Menambahkan data baru untuk Aktivitas M B K M Flagship.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "InsertAktivitasMBKMFlagship",
  "token": "token",
  "key": {
    "id_mbkm_flagship": "dec87645-cdd8-4021-bf00-e8b7b61264b4"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_aktivitasmbkmflagship": "uuid-baru"
  }
}
```

## `InsertAktivitasMahasiswa`

Menambahkan data baru untuk Aktivitas Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertAktivitasMahasiswa",
  "token": "token",
  "record": {
    "program_mbkm": "1",
    "jenis_anggota": "0",
    "id_jenis_aktivitas": "3",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "id_semester": "20211",
    "judul": "Testing Webservice Feeder",
    "keterangan": "Testing webservice menggunakan nodejs",
    "lokasi": "Sidoarjo",
    "sk_tugas": "043/Pasca.6/II/2020",
    "tanggal_sk_tugas": "2020-02-05",
    "tanggal_mulai": "2020-02-05",
    "tanggal_selesai": "2024-02-05"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_aktivitasmahasiswa": "uuid-baru"
  }
}
```

## `InsertAnggotaAktivitasKampusMahasiswa`

Menambahkan data baru untuk Anggota Aktivitas Kampus Mahasiswa.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertAnggotaAktivitasKampusMahasiswa",
  "token": "token",
  "record": {
    "id_aktivitas": "647c41f4-c13f-4c1e-a07c-13e3c471a6a0",
    "id_registrasi_mahasiswa": "49c2d3f2-c8dc-4f50-846f-db5271f0cdc0",
    "jenis_peran": "2"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_anggotaaktivitaskampusmahasiswa": "uuid-baru"
  }
}
```

## `InsertAnggotaAktivitasMahasiswa`

Menambahkan data baru untuk Anggota Aktivitas Mahasiswa.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertAnggotaAktivitasMahasiswa",
  "token": "token",
  "record": {
    "id_aktivitas": "c759694d-2ade-444b-b644-5f8f6cece9e4",
    "id_registrasi_mahasiswa": "86bc33dc-d94c-46d0-8d7d-561b2074b8d5",
    "jenis_peran": "2"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_anggotaaktivitasmahasiswa": "uuid-baru"
  }
}
```

## `InsertBimbingMahasiswa`

Menambahkan data baru untuk Bimbing Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertBimbingMahasiswa",
  "token": "token",
  "record": {
    "id_aktivitas": "9cac6af7-75a7-4d57-9438-1b1aa71133cf",
    "id_kategori_kegiatan": "110300",
    "id_dosen": "9dcce35b-40e3-476d-a89a-3f57c283246f",
    "pembimbing_ke": "2"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_bimbingmahasiswa": "uuid-baru"
  }
}
```

## `InsertBiodataMahasiswa`

Menambahkan data baru untuk Biodata Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertBiodataMahasiswa",
  "token": "token",
  "record": {
    "nama_mahasiswa": "MAHASISWA CONTOH",
    "jenis_kelamin": "L",
    "tempat_lahir": "Kota Contoh",
    "tanggal_lahir": "2021/07/03",
    "id_agama": 2,
    "nik": "3273012345678901",
    "nisn": "0012345678",
    "kewarganegaraan": "IT",
    "jalan": "Jl. Contoh No. 1",
    "dusun": "Contoh",
    "rt": "1",
    "rw": "1",
    "kelurahan": "Contoh",
    "kode_pos": "12345",
    "id_wilayah": "016300  ",
    "id_jenis_tinggal": "3",
    "id_alat_transportasi": "5",
    "telepon": "081234567890",
    "handphone": "081234567890",
    "email": "contoh@example.ac.id",
    "penerima_kps": "Ya",
    "nomor_kps": "12",
    "nik_ayah": "3273012345678902",
    "nama_ayah": "AYAH CONTOH",
    "tanggal_lahir_ayah": "1970/08/01",
    "id_pendidikan_ayah": "6",
    "id_pekerjaan_ayah": 3,
    "id_penghasilan_ayah": 14,
    "nik_ibu": "3273012345678903",
    "nama_ibu_kandung": "IBU CONTOH",
    "tanggal_lahir_ibu": "1976/04/13",
    "id_pendidikan_ibu": "5",
    "id_pekerjaan_ibu": 8,
    "id_penghasilan_ibu": 13,
    "npwp": "123456789012345",
    "nama_wali": "WALI CONTOH",
    "tanggal_lahir_wali": "2021/08/19",
    "id_pendidikan_wali": "6",
    "id_pekerjaan_wali": 6,
    "id_penghasilan_wali": 15,
    "id_kebutuhan_khusus_mahasiswa": 0,
    "id_kebutuhan_khusus_ayah": 0,
    "id_kebutuhan_khusus_ibu": 0
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_biodatamahasiswa": "uuid-baru"
  }
}
```

## `InsertMahasiswaLulusDO`

Menambahkan data baru untuk Mahasiswa Lulus D O.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertMahasiswaLulusDO",
  "token": "token",
  "record": {
    "id_registrasi_mahasiswa": "64430f5d-75f4-4568-88e1-378169605007",
    "id_jenis_keluar": "1",
    "tanggal_keluar": "2020-08-28",
    "id_periode_keluar": "20201",
    "keterangan": "Tugas akhir persona",
    "nomor_sk_yudisium": "217/A.7/S/VIII/202",
    "tanggal_sk_yudisium": "2020-08-28",
    "ipk": "2",
    "nomor_ijazah": "861312020000329s",
    "jalur_skripsi": 1,
    "judul_skripsi": "asdasdasdasd",
    "bulan_awal_bimbingan": "2020-08-28",
    "bulan_akhir_bimbingan": "2020-08-28"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_mahasiswalulusdo": "uuid-baru"
  }
}
```

## `InsertNilaiTransferPendidikanMahasiswa`

Menambahkan data baru untuk Nilai Transfer Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertNilaiTransferPendidikanMahasiswa",
  "token": "token",
  "record": {
    "id_registrasi_mahasiswa": "cae069fe-6315-49f6-b37b-4d1ad3970320",
    "kode_mata_kuliah_asal": "MK1011111",
    "nama_mata_kuliah_asal": "Machine Learning",
    "sks_mata_kuliah_asal": 12,
    "nilai_huruf_asal": "A",
    "id_matkul": "44cb9f49-aae1-4e32-aaf5-0f519c7529d0",
    "sks_mata_kuliah_diakui": 12,
    "nilai_huruf_diakui": "A",
    "nilai_angka_diakui": 4,
    "id_perguruan_tinggi": "c6d8eaee-834c-42a3-aed2-0064dec2e2ea",
    "id_semester": "20221",
    "id_aktivitas": "78522954-eb56-4d3c-a495-2fa40c83fd2e"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_nilaitransferpendidikanmahasiswa": "uuid-baru"
  }
}
```

## `InsertPerkuliahanMahasiswa`

Menambahkan data baru untuk Perkuliahan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertPerkuliahanMahasiswa",
  "token": "token",
  "record": {
    "id_registrasi_mahasiswa": "ba00529a-ea55-491f-a6e3-ce91dc668a4f",
    "id_semester": "20201",
    "id_status_mahasiswa": "A",
    "ips": "2.47",
    "ipk": "33.47",
    "sks_semester": "13",
    "total_sks": "90",
    "biaya_kuliah_smt": "0",
    "id_pembiayaan": "1"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_perkuliahanmahasiswa": "uuid-baru"
  }
}
```

## `InsertPerubahanRiwayatPendidikan`

Menambahkan data baru untuk Perubahan Riwayat Pendidikan.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertPerubahanRiwayatPendidikan",
  "token": "token",
  "record": {
    "id_semester": "20202",
    "id_registrasi_mahasiswa": "1378f1a3-85c7-4c50-9997-fa29e14913fe",
    "id_fakultas": "43cd4954-f233-4d7a-ab14-0996eb17b81d",
    "id_prodi_baru": "83deba42-e638-4d01-abf9-fa054e9ab172",
    "nim_lama": "121233",
    "nim_baru": "132134",
    "tanggal_masuk": "2018/07/01",
    "tanggal_pindah": "2020/08/02"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_perubahanriwayatpendidikan": "uuid-baru"
  }
}
```

## `InsertPrestasiMahasiswa`

Menambahkan data baru untuk Prestasi Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertPrestasiMahasiswa",
  "token": "token",
  "record": {
    "id_mahasiswa": "02b944e1-5818-408c-9417-dd52eff99d51",
    "id_jenis_prestasi": "2",
    "id_tingkat_prestasi": "1",
    "nama_prestasi": "PCC",
    "tahun_prestasi": "2020",
    "penyelenggara": "PNJ",
    "peringkat": "1",
    "id_aktivitas": null
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_prestasimahasiswa": "uuid-baru"
  }
}
```

## `InsertRiwayatPendidikanMahasiswa`

Menambahkan data baru untuk Riwayat Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertRiwayatPendidikanMahasiswa",
  "token": "token",
  "record": {
    "id_mahasiswa": "0064175e-0061-429e-997f-81906aaeb63b",
    "nim": "2301010001",
    "id_jenis_daftar": "1",
    "id_jalur_daftar": "3",
    "id_periode_masuk": "20201",
    "tanggal_daftar": "2020/03/04",
    "id_perguruan_tinggi": "72e574bb-36a9-4b13-89e0-ad89ffe618ff",
    "id_prodi": "89a3e297-8f39-4035-8a82-707297484e64",
    "id_perguruan_tinggi_asal": "",
    "id_prodi_asal": "",
    "id_bidang_minat": null,
    "sks_diakui": "10",
    "nama_prodi_asal": "",
    "id_pembiayaan": "1",
    "biaya_masuk": 11
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_riwayatpendidikanmahasiswa": "uuid-baru"
  }
}
```

## `InsertTranskripMahasiswa`

Menambahkan data baru untuk Transkrip Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertTranskripMahasiswa",
  "token": "token",
  "record": {
    "id_registrasi_mahasiswa": "e8eebd63-22d0-4043-8e58-86a529f8c2b0",
    "id_matkul": "d51e44a6-4c3f-4ac2-9e03-ab9548cb2c07",
    "id_kelas_kuliah": "014c0a40-36f8-4038-a4d9-6de2dcc99b94",
    "id_nilai_transfer": null,
    "id_konversi_aktivitas": null,
    "smt_diambil": "2"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_transkripmahasiswa": "uuid-baru"
  }
}
```

## `InsertUjiMahasiswa`

Menambahkan data baru untuk Uji Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "InsertUjiMahasiswa",
  "token": "token",
  "record": {
    "id_aktivitas": "3bd4e56b-64a1-4e98-82ef-09ada58eab02",
    "id_kategori_kegiatan": "110502",
    "id_dosen": "237f9fff-3b9b-4eb4-9b24-efadd5b9532b",
    "penguji_ke": "1"
  }
}
```
Contoh respons ⚠ placeholder:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_ujimahasiswa": "uuid-baru"
  }
}
```

## `KlaimMahasiswaLampau`

Fungsi webservice untuk Klaim Mahasiswa Lampau.  
Folder katalog: Periode Lampau

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |

Contoh request:
```json
{
  "act": "KlaimMahasiswaLampau",
  "token": "token",
  "record": {
    "nim": "",
    "nik": ""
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

## `RestoreBiodataMahasiswa`

Memulihkan / mengembalikan data terhapus untuk Biodata Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "RestoreBiodataMahasiswa",
  "token": "token",
  "key": {
    "id_mahasiswa": "b8022530-fc70-4ffb-a871-e1a021222429"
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

## `RestorePrestasiMahasiswa`

Memulihkan / mengembalikan data terhapus untuk Prestasi Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "RestorePrestasiMahasiswa",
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

## `RestoreRiwayatPendidikanMahasiswa`

Memulihkan / mengembalikan data terhapus untuk Riwayat Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "token": "token",
  "key": {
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

## `ResyncMahasiswaLulusDO`

Menandai data Mahasiswa Lulus / DO yang sudah tersinkronisasi agar dikirim ulang pada sinkronisasi berikutnya.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `key` | Object (Required) | Berisi id_registrasi_mahasiswa yang akan ditandai untuk sinkronisasi ulang |

Contoh request:
```json
{
  "act": "ResyncMahasiswaLulusDO",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "64430f5d-75f4-4568-88e1-378169605007"
  }
}
```
Contoh respons:
```json
{
  "error_code": 0,
  "error_desc": "",
  "data": {
    "id_registrasi_mahasiswa": "64430f5d-75f4-4568-88e1-378169605007"
  }
}
```

## `UpdateAktivitasMahasiswa`

Memperbarui / mengubah data Aktivitas Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateAktivitasMahasiswa",
  "token": "token",
  "key": {
    "id_aktivitas": "65a6be1f-77dd-4da1-8d70-e92e4a85f439"
  },
  "record": {
    "program_mbkm": "0",
    "jenis_anggota": "0",
    "id_jenis_aktivitas": "3",
    "id_prodi": "982191f8-7110-41da-a6d4-439dfe939677",
    "id_semester": "20211",
    "judul": "Testing Webservice Fee444 2",
    "keterangan": "Testing webservice menggunakan nodejs",
    "lokasi": "Sidoarjo",
    "sk_tugas": "043/Pasca.6/II/2020",
    "tanggal_sk_tugas": "2020-02-05",
    "tanggal_mulai": "2024-02-05",
    "tanggal_selesai": "2021-02-05"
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

## `UpdateAnggotaAktivitasKampusMahasiswa`

Memperbarui / mengubah data Anggota Aktivitas Kampus Mahasiswa.  
Folder katalog: Kurikulum

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateAnggotaAktivitasKampusMahasiswa",
  "token": "token",
  "record": {
    "id_aktivitas": "647c41f4-c13f-4c1e-a07c-13e3c471a6a0",
    "id_registrasi_mahasiswa": "49c2d3f2-c8dc-4f50-846f-db5271f0cdc0",
    "jenis_peran": "1"
  },
  "key": {
    "id_anggota": "48231544-5d9e-4c0c-85a2-a46c7d60cf9b"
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

## `UpdateBimbingMahasiswa`

Memperbarui / mengubah data Bimbing Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "UpdateBimbingMahasiswa",
  "token": "{TOKEN_ANDA}",
  "key": {},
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

## `UpdateBiodataMahasiswa`

Memperbarui / mengubah data Biodata Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateBiodataMahasiswa",
  "token": "token",
  "key": {
    "id_mahasiswa": "8d280026-d000-4c9e-bfc5-02e5903e0061"
  },
  "record": {
    "npwp": "123456789012345"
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

## `UpdateMahasiswaLulusDO`

Memperbarui / mengubah data Mahasiswa Lulus D O.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "UpdateMahasiswaLulusDO",
  "token": "{TOKEN_ANDA}",
  "key": {},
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

## `UpdateNilaiTransferPendidikanMahasiswa`

Memperbarui / mengubah data Nilai Transfer Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateNilaiTransferPendidikanMahasiswa",
  "token": "token",
  "key": {
    "id_transfer": "963e5c8e-49d5-4ea4-b738-d38285e6c978"
  },
  "record": {
    "id_registrasi_mahasiswa": "cae069fe-6315-49f6-b37b-4d1ad3970320",
    "kode_mata_kuliah_asal": "MK10113333",
    "nama_mata_kuliah_asal": "Machine Learning",
    "sks_mata_kuliah_asal": 12,
    "nilai_huruf_asal": "A",
    "id_matkul": "50bf8192-b5a9-47a8-a9a5-0f72d7737631",
    "sks_mata_kuliah_diakui": 12,
    "nilai_huruf_diakui": "A",
    "nilai_angka_diakui": 4,
    "id_perguruan_tinggi": "c6d8eaee-834c-42a3-aed2-0064dec2e2ea",
    "id_semester": "20221",
    "id_aktivitas": "78522954-eb56-4d3c-a495-2fa40c83fd2e"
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

## `UpdatePerkuliahanMahasiswa`

Memperbarui / mengubah data Perkuliahan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdatePerkuliahanMahasiswa",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "ba00529a-ea55-491f-a6e3-ce91dc668a4f",
    "id_semester": "20201"
  },
  "record": {
    "id_status_mahasiswa": "A",
    "ips": "2.57",
    "ipk": "2.67",
    "sks_semester": "2",
    "total_sks": "30",
    "biaya_kuliah_smt": "11110",
    "id_pembiayaan": "1"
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

## `UpdatePerubahanRiwayatPendidikan`

Memperbarui / mengubah data Perubahan Riwayat Pendidikan.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdatePerubahanRiwayatPendidikan",
  "token": "token",
  "key": {
    "id_riwayat_registrasi_mahasiswa": "c558e7bf-746b-4280-984a-ef58b6cce9b2"
  },
  "record": {
    "id_semester": "20202",
    "id_prodi_baru": "83deba42-e638-4d01-abf9-fa054e9ab172",
    "nim_baru": "132134",
    "tanggal_pindah": "2020/08/02"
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

## `UpdatePrestasiMahasiswa`

Memperbarui / mengubah data Prestasi Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdatePrestasiMahasiswa",
  "token": "token",
  "key": {
    "id_prestasi": "5c469fca-7a1f-42d3-8736-03ab0bf87421"
  },
  "record": {
    "id_mahasiswa": "02b944e1-5818-408c-9417-dd52eff99d51",
    "id_perguruan_tinggi": "1a8d3b72-69c4-41c3-ae7d-ea9bad6a860c",
    "id_jenis_prestasi": "2",
    "id_tingkat_prestasi": "1",
    "nama_prestasi": "PCC",
    "tahun_prestasi": "2020",
    "penyelenggara": "PNJ",
    "peringkat": "1",
    "id_aktivitas": null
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

## `UpdateRiwayatPendidikanMahasiswa`

Memperbarui / mengubah data Riwayat Pendidikan Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `record` | Object (Required) | Object data yang akan disimpan / diupdate |
| `key` | Object (Required) | Object kunci primer atau identifikasi baris |

Contoh request:
```json
{
  "act": "UpdateRiwayatPendidikanMahasiswa",
  "token": "token",
  "key": {
    "id_registrasi_mahasiswa": "8e611836-8d6e-4bec-b40e-719c49709e3b"
  },
  "record": {
    "nim": "2301010001",
    "id_jenis_daftar": "1",
    "id_jalur_daftar": "3",
    "id_periode_masuk": "20201",
    "tanggal_daftar": "2020/03/04",
    "id_perguruan_tinggi": "72e574bb-36a9-4b13-89e0-ad89ffe618ff",
    "id_prodi": "89a3e297-8f39-4035-8a82-707297484e64",
    "id_perguruan_tinggi_asal": "",
    "id_prodi_asal": "",
    "id_bidang_minat": null,
    "sks_diakui": "10",
    "nama_prodi_asal": "",
    "id_pembiayaan": "1",
    "biaya_masuk": 11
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

## `UpdateUjiMahasiswa`

Memperbarui / mengubah data Uji Mahasiswa.  
Folder katalog: Mahasiswa

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token otentikasi valid |

Contoh request:
```json
{
  "act": "UpdateUjiMahasiswa",
  "token": "{TOKEN_ANDA}",
  "key": {},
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
