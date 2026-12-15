# neo-feeder-3.1

Skill (agent skill) untuk **Neo Feeder PDDikti** — panduan pelaporan, alur input, dan
integrasi **Web Service** — untuk mengembangkan SIAKAD, maupun menguji kesesuaian SIAKAD yang
sudah ada terhadap kebutuhan dan alur Neo Feeder. Dilengkapi koleksi Postman seluruh aksi.

Dua lapis sumber:

1. **Terukur (3.1)** — diverifikasi terhadap instalasi Neo Feeder nyata lewat endpoint
   **sandbox**: 223 aksi dipetakan dengan `GetDictionary`, 139 aksi baca dipanggil, 50 aksi tulis
   dijalankan sampai siklus penuh `Insert → Get → Update → Delete`.
2. **Dokumentasi resmi (4.0.0)** — isi utuh halaman **Panduan & Alur Input** dan **Webservice**
   Neo Feeder v4.0.0 (database 3.55), diekstrak dari bundle UI-nya: 6 tahap alur input, kamus
   57 menu, Checkpoint 1 & 2, klasifikasi perbaikan data dan pembukaan periode lampau Tipe 1/2/3,
   whitelist IP, dan katalog 247 fungsi WS. Di mana dokumentasi keliru (nama aksi yang tidak
   ada, contoh nilai yang melanggar validasi), skill mencatat koreksinya.

## Isi

| Berkas | Isi |
|---|---|
| `SKILL.md` | Model mental, alur 6 tahap & checkpoint, tiga jalur perbaikan data, protokol, 7 jebakan termahal, semantik ID, aksi tersering |
| `references/panduan-pelaporan.md` | Panduan pelaporan lengkap: roadmap 6 tahap, kamus fungsi & aturan tiap menu, Checkpoint 1/2, perbaikan data, periode lampau Tipe 1/2/3 (syarat dokumen, matriks menu × tipe, alur teknis) |
| `references/panduan-webservice.md` | Panduan integrasi WS: arsitektur, endpoint Live/Sandbox, whitelist IP & `403`, standar respons, contoh kode resmi dan kekurangannya, API tester, Generic CRUD, koreksi atas dokumentasi |
| `references/uji-kesesuaian.md` | Daftar periksa berbukti untuk menilai SIAKAD terhadap Neo Feeder |
| `references/katalog-ws-v4.md` | Indeks 247 aksi v4.x, 24 aksi baru, peringatan kualitas contoh katalog |
| `references/katalog-ws-v4/*.md` | Rincian per aksi per kategori: parameter, contoh request & respons |
| `references/aksi.md` | Katalog **223 aksi** terverifikasi: bentuk parameter (`key`/`record`/`filter`) |
| `references/skema-data.md` | 25 entitas: kolom tulis + tipe PostgreSQL + wajib/opsional, kolom yang benar-benar dikembalikan `Get*`, peta relasi 51 kolom ID |
| `references/perilaku.md` | 16 perilaku terukur — arti tiap `error_code`, tulisan yang hilang diam-diam, Insert yang menjawab sukses untuk baris hantu, kode akses `100/105/106/403` |
| `references/alur-dan-aturan-3.1.md` | Rantai ketergantungan ID, dua fase AKM, 10 aturan baru versi 3.1 |
| `references/integrasi-siakad.md` | Pola integrasi SIAKAD: Pull/Push/Check terpisah, status per baris, idempotensi, antrian |
| `scripts/feeder.py` | Probe CLI: `ping`, `catalog`, `exists`, `dict`, `call`, `page` (paginasi benar) |
| `scripts/cek_aksi.py` | Pindai kode SIAKAD: nama `act` yang tidak ada (penyebab request menggantung) |
| `scripts/katalog_ws.py` | Tarik ulang katalog WS & data panduan dari Neo Feeder 4.x tanpa login, lalu render ke Markdown |
| `assets/ws-catalog-v4.0.0.json`, `assets/panduan-v4.0.0.json` | Data mentah katalog & panduan v4.0.0 (contoh data pribadi dianonimkan) |
| `assets/NeoFeeder-3.1.postman_collection.json` | 223 request dalam 18 folder, tabel field per aksi, auto-simpan token, 95 contoh request/response nyata |
| `assets/NeoFeeder-3.1.postman_environment.json` | Environment sandbox kosong |

## Pasang sebagai skill

```bash
git clone https://github.com/Ahnaffaiz/neo-feeder-skill.git ~/.claude/skills/neo-feeder-3.1
```

Skill aktif saat percakapan menyinggung Neo Feeder, PDDikti, Feeder, Dikti, sinkronisasi SIAKAD,
alur pelaporan, checkpoint, periode lampau, KRS, kelas kuliah, AKM, nilai komponen, kurikulum,
RPS, lulus/DO, MBKM — juga saat muncul gejala "sinkron menggantung", "tulisan hilang
diam-diam", `403` dari web service, atau sebuah `error_code` Feeder.

## Pakai koleksi Postman-nya saja

1. Import `assets/NeoFeeder-3.1.postman_collection.json` dan `...environment.json`.
2. Isi `baseUrl` (URL penuh file web service, mis. `https://feeder.kampus.ac.id/ws/sandbox2.php`),
   `username`, `password`.
3. Jalankan **01 - Autentikasi & sistem → GetToken**; token tersimpan otomatis.

## Periksa instalasi & SIAKAD sendiri

```bash
export FEEDER_URL=https://feeder.kampus.ac.id/ws/sandbox2.php FEEDER_USER=... FEEDER_PASS=...
python3 scripts/feeder.py catalog                  # daftar aksi instalasi ini
python3 scripts/feeder.py exists InsertKelasKuliah # ada / tidak
python3 scripts/feeder.py dict  InsertKelasKuliah  # skema request & response

python3 scripts/cek_aksi.py /path/ke/siakad        # nama aksi salah di kode SIAKAD
python3 scripts/katalog_ws.py extract https://feeder.kampus.ac.id out/   # katalog versi instalasi itu
```

## Catatan

- **Selalu uji di sandbox** (`sandbox2.php`), bukan `live2.php`.
- **Contoh respons sudah dianonimkan.** Nama, NIK, NISN, NIM, email, nomor telepon, tempat lahir
  dan alamat diganti nilai contoh. Bentuk data, nama kolom, tipe, dan `error_code` tetap.
- Tiap instalasi Neo Feeder bisa berbeda versi. Bila ada yang tidak cocok, **instalasi yang
  dihadapi adalah kebenarannya** — verifikasi dengan `scripts/feeder.py`.
