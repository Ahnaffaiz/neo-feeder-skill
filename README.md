# neo-feeder-3.1

Skill (agent skill) untuk **Web Service Neo Feeder 3.1 — PDDikti**, plus koleksi Postman berisi
seluruh aksi web service-nya.

Isinya bukan salinan dokumentasi. Seluruhnya diverifikasi terhadap instalasi Neo Feeder nyata
lewat endpoint **sandbox**: 223 aksi dipetakan dengan `GetDictionary`, 139 aksi baca dipanggil,
50 aksi tulis dijalankan sampai siklus penuh `Insert → Get → Update → Delete`.

## Isi

| Berkas | Isi |
|---|---|
| `SKILL.md` | Model mental, protokol, 6 jebakan termahal, semantik ID, aksi tersering |
| `references/aksi.md` | Katalog **223 aksi** per domain: bentuk parameter (`key`/`record`/`filter`) dan keterangannya |
| `references/skema-data.md` | 25 entitas: kolom tulis + tipe PostgreSQL + wajib/opsional, kolom yang benar-benar dikembalikan `Get*`, peta relasi 51 kolom ID antar-web-service |
| `references/perilaku.md` | 15 perilaku terukur beserta buktinya — arti tiap `error_code`, tulisan yang hilang diam-diam, Insert yang menjawab sukses untuk baris hantu |
| `references/alur-dan-aturan-3.1.md` | Rantai ketergantungan pelaporan satu semester, dua fase AKM, 10 aturan baru versi 3.1 |
| `references/integrasi-siakad.md` | Pola integrasi SIAKAD: Pull/Push/Check terpisah, status per baris, idempotensi, antrian |
| `scripts/feeder.py` | Probe CLI: `ping`, `catalog`, `exists`, `dict`, `call`, `page` (paginasi benar) |
| `assets/NeoFeeder-3.1.postman_collection.json` | 223 request dalam 18 folder, tabel field request/response per aksi, auto-simpan token, 95 contoh request/response nyata |
| `assets/NeoFeeder-3.1.postman_environment.json` | Environment sandbox kosong |

## Pasang sebagai skill

```bash
git clone https://github.com/Ahnaffaiz/neo-feeder-skill.git ~/.claude/skills/neo-feeder-3.1
```

Skill aktif saat percakapan menyinggung Neo Feeder, PDDikti, Feeder, Dikti, sinkronisasi SIAKAD,
KRS, kelas kuliah, AKM, nilai komponen, kurikulum, RPS, lulus/DO, MBKM — juga saat muncul gejala
"sinkron menggantung", "tulisan hilang diam-diam", atau sebuah `error_code` Feeder.

## Pakai koleksi Postman-nya saja

1. Import `assets/NeoFeeder-3.1.postman_collection.json` dan `...environment.json`.
2. Isi `baseUrl` (URL penuh file web service, mis. `https://feeder.kampus.ac.id/ws/sandbox2.php`),
   `username`, `password`.
3. Jalankan **01 - Autentikasi & sistem → GetToken**; token tersimpan otomatis.

## Periksa instalasi sendiri

```bash
export FEEDER_URL=https://feeder.kampus.ac.id/ws/sandbox2.php FEEDER_USER=... FEEDER_PASS=...
python3 scripts/feeder.py catalog                  # daftar aksi instalasi ini
python3 scripts/feeder.py exists InsertKelasKuliah # ada / tidak
python3 scripts/feeder.py dict  InsertKelasKuliah  # skema request & response
```

## Catatan

- **Selalu uji di sandbox** (`sandbox2.php`), bukan `live2.php`.
- **Contoh respons sudah dianonimkan.** Nama, NIK, NISN, NUPTK, NIM, email, nomor telepon,
  tempat lahir dan alamat diganti nilai contoh. Bentuk data, nama kolom, tipe, dan `error_code`
  tetap persis seperti yang dikembalikan instalasi nyata.
- Tiap instalasi Neo Feeder bisa berbeda versi. Bila ada yang tidak cocok, **instalasi yang
  dihadapi adalah kebenarannya** — verifikasi dengan `scripts/feeder.py`.
