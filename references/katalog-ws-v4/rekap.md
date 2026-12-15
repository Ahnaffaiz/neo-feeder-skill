# Katalog WS Neo Feeder 4.x — Rekapitulasi & Export (1 fungsi)

Dihasilkan `scripts/katalog_ws.py render` dari katalog halaman `#/webservice`. Contoh data
pribadi sudah dianonimkan. **Contoh di katalog adalah ilustrasi pembuat UI, bukan hasil
panggilan nyata** — bila ditandai ⚠ placeholder, bentuk responsnya jangan dipercaya; untuk
kolom dan kunci respons yang terverifikasi lihat `../skema-data.md`.

## `GetRekapLaporan`

Mendapatkan rekap pelaporan per program studi dan periode, meliputi mahasiswa baru, kelas perkuliahan, KRS, aktivitas kuliah, dan nilai mahasiswa.  
Folder katalog: Rekap

| Parameter | Tipe | Keterangan |
|---|---|---|
| `token` | String (Required) | Token autentikasi aktif dari GetToken |
| `filter` | String (Optional) | Ekspresi filter opsional. Kolom: id_prodi, nama_program_studi, id_periode, nama_periode, mahasiswa_baru, kelas_perkuliahan, krs_mahasiswa, aktivitas_kuliah_mahasiswa, nilai_mahasiswa. |
| `order` | String (Optional) | Urutan opsional menggunakan kolom respons, misalnya nama_program_studi ASC atau id_periode DESC. |
| `limit` | Integer (Optional) | Batas maksimal jumlah baris data |
| `offset` | Integer (Optional) | Indeks baris mulai (offset) |

Contoh request:
```json
{
  "act": "GetRekapLaporan",
  "token": "token",
  "filter": "id_periode = '20251'",
  "order": "nama_program_studi ASC",
  "limit": 5,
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
      "id_prodi": "3a1e3b21-0fd8-4ef7-a51a-30a7866e6f31",
      "nama_program_studi": "Teknik Informatika",
      "id_periode": "20251",
      "nama_periode": "2024/2025 Genap",
      "mahasiswa_baru": "120",
      "kelas_perkuliahan": "35",
      "krs_mahasiswa": "640",
      "aktivitas_kuliah_mahasiswa": "615",
      "nilai_mahasiswa": "600"
    }
  ]
}
```
