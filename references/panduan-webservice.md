# Panduan integrasi Web Service Neo Feeder 4.x

Sumber: halaman **Webservice** (`#/webservice`: tab Cara Penggunaan, Katalog Fungsi, Contoh Kode
Pemrograman, API Tester Interaktif), halaman **Whitelist IP** (`#/webservice/whitelist`), dan
tab 3 halaman Panduan — Neo Feeder v4.0.0 (database 3.55). Halaman ini hanya untuk Admin PT
(role 3). Bagian "Koreksi skill" mencatat di mana isi halaman berbeda dari perilaku terukur.

## Arsitektur

Neo Feeder menyediakan API bergaya **JSON-RPC**: satu endpoint, satu metode (`POST`), aksi
ditentukan field `act` di body. Tujuannya pertukaran data otomatis dari SIAKAD kampus ke
database **lokal** Neo Feeder; data baru sampai ke PDDikti pusat setelah **Sinkronisasi**
dijalankan di aplikasi.

| | Live (produksi) | Sandbox (simulasi & uji) |
|---|---|---|
| Endpoint | `http://[HOST]:[PORT]/ws/live2.php` | `http://[HOST]:[PORT]/ws/sandbox2.php` |
| Isi | Database pelaporan resmi | Database terpisah; tidak menyentuh data Live |

- `HOST:PORT` sama dengan alamat UI Neo Feeder (port bawaan 80/443 bila tidak ditulis).
- Format body **identik** untuk keduanya — pindah target cukup dengan mengganti URL.
- Header: `Content-Type: application/json` dan `Accept: application/json`.
- Database yang dipakai UI diatur di **Pengaturan Database** (`#/pengaturan/sandbox`). Sandbox
  untuk simulasi; Sinkronisasi ke pusat hanya dari Live.

## Langkah integrasi (versi halaman Webservice)

1. **Atur whitelist IP klien (opsional).** Lihat bagian Whitelist.
2. **Minta token sesi** — `{"act":"GetToken","username":"…","password":"…"}` memakai akun
   pengguna Neo Feeder (akun PDDIKTI) yang punya hak akses Web Service. Hasilnya **JWT** di `data.token`.
3. **Sertakan `token` di setiap request data** bersama `act` dan parameter `filter`, `order`,
   `limit`, `offset`, atau `key`/`record`.
4. **Pilih endpoint** Live atau Sandbox.
5. **Evaluasi respons**: `error_code` 0 = sukses, > 0 = error/validasi; baca `data` atau
   `error_desc`.

```json
{ "act": "GetToken", "username": "admin_siakad", "password": "…" }

{ "act": "GetListMahasiswa", "token": "eyJhbGciOi...", "filter": "id_prodi='…'", "limit": 10, "offset": 0 }
```

## Standar respons

| Field | Tipe | Arti |
|---|---|---|
| `error_code` | Integer | `0` sukses. `403` whitelist berisi entri dan IP pemanggil tidak diizinkan. `100` token tidak valid. `106` hak akses tidak sesuai. Kode lain: lihat `perilaku.md`. |
| `error_desc` | String | Pesan kesalahan / penolakan IP; string kosong bila sukses. |
| `data` | Array / Object / String | Hasil query, objek kunci hasil tulis, pesan (`"Data berhasil diproses"`), atau token. |

Catatan terukur: `error_code` bisa datang sebagai **string**; normalisasi sekali setelah decode.
Token kedaluwarsa menghasilkan `105` (ambil token baru, ulangi sekali). `GetCount*` mengembalikan
angka sebagai string.

## Whitelist IP / domain

Diatur di **Kelola Whitelist IP** (`#/webservice/whitelist`). Aturannya berlaku sama untuk
Live dan Sandbox:

- **Tabel kosong** → semua IP boleh terhubung.
- **Ada entri** → hanya IP/domain berstatus **Aktif** yang cocok dengan IP sumber yang
  diizinkan. Semua entri nonaktif **tetap** berarti pembatasan aktif. Untuk membuka akses semua
  IP, hapus seluruh entri.
- Akses internal server (localhost `127.0.0.1`) **selalu** diizinkan tanpa didaftarkan.
- Entri domain harus berhasil di-resolve DNS. Kegagalan DNS atau kegagalan membaca aturan
  **tidak** membuka akses umum (gagal-tertutup).
- Whitelist tidak menggantikan autentikasi: `GetToken` dan token tetap wajib di kedua mode.
- IP ditolak → `error_code 403` dengan `error_desc` penolakan IP.

Gejala khas: SIAKAD mendapat `403` padahal kredensial benar dan panggilan dari mesin lain
berhasil. Penyebabnya IP keluar (egress) server SIAKAD tidak terdaftar/aktif di whitelist —
perhatikan NAT, proxy, IP publik vs privat, dan IPv6. Perbaikan: daftarkan IP egress itu
berstatus Aktif, atau kosongkan tabel bila memang tidak ingin membatasi.

## Contoh kode di halaman (ringkas) dan yang harus ditambahkan

Halaman memberi template PHP (cURL), Python (requests), Node.js (Axios), dan cURL CLI. Semua
berpola sama: `GetToken` → simpan `data.token` → panggil `GetListMahasiswa`/`GetProfilPT`.
Template PHP-nya:

```php
function callFeederWs($endpoint, $payload) {
    $ch = curl_init($endpoint);
    $jsonData = json_encode($payload);
    curl_setopt($ch, CURLOPT_CUSTOMREQUEST, "POST");
    curl_setopt($ch, CURLOPT_POSTFIELDS, $jsonData);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json',
                                          'Content-Length: ' . strlen($jsonData)]);
    $result = curl_exec($ch);
    curl_close($ch);
    return json_decode($result, true);
}
$token = callFeederWs($endpoint, ["act" => "GetToken", "username" => "…", "password" => "…"])['data']['token'];
$mhs   = callFeederWs($endpoint, ["act" => "GetListMahasiswa", "token" => $token, "limit" => 10, "offset" => 0]);
```

Template ini cukup untuk mencoba, **tidak** untuk kode sinkronisasi. Yang wajib ditambahkan
(alasannya di `perilaku.md` dan `integrasi-siakad.md`):

| Kekurangan template | Akibat | Yang benar |
|---|---|---|
| Tanpa timeout | Nama `act` salah membuat request menggantung selamanya | Timeout eksplisit per panggilan (connect + total) |
| Tidak memeriksa `error_code` (PHP, Python data) | Penolakan validasi dianggap sukses | Normalisasi `error_code` ke int; hanya `0` yang sukses |
| `limit: 10` sekali panggil | Data terpotong | Ulangi `offset` sampai halaman < `limit`; gagalkan seluruh tarikan bila satu halaman gagal |
| Tidak menangani token kedaluwarsa | Sinkron panjang gagal di tengah | Pada `105` ambil token baru, ulangi sekali |
| Contoh langsung ke `live2.php` | Data uji masuk pelaporan resmi | Kembangkan & uji di `sandbox2.php` |
| Tidak ada read-back | `error_code 0` dianggap tersimpan | Baca ulang via `Get*` dengan natural key sebelum menandai `synced` |

## API Tester interaktif

Konsol di halaman (`Target Database: Live / Sandbox`, isian username/password, tombol **Get
Token Otomatis** yang menyisipkan token ke body, editor JSON, **Kirim Request**, tampilan
status HTTP, waktu, dan body respons). Tombol **Uji Fungsi Ini** di katalog menyalin contoh
request aksi ke konsol. Target bawaannya **Live** — pilih Sandbox sebelum mencoba aksi tulis.

## Katalog fungsi

247 fungsi dalam kategori: Autentikasi & Sistem (`AUTH`), Mahasiswa (`MHS`), Dosen & Pengajar
(`DOSEN`), Kelas & Perkuliahan (`PERKULIAHAN`), Nilai & Evaluasi (`NILAI`), Kurikulum & Mata
Kuliah (`KURIKULUM`), Aktivitas & MBKM (`AKTIVITAS`), Rekapitulasi & Export (`REKAP`), Data
Referensi / Master (`REFERENSI`), plus `LAINNYA` dan `GENERIC`. Ringkasan kegunaan kategori
menurut halaman Panduan (tab 3), total 241 tampil + 6 tersembunyi:

| Kategori | Jumlah | Kegunaan utama | Contoh (urutan katalog) |
|---|---|---|---|
| MHS | 87 | Biodata, registrasi, nilai transfer, transkrip & kelulusan | `GetMonitoringAkademikSummary`, `GetMonitoringAkademikList`, `DeleteAktivitasMahasiswa`, `DeleteAnggotaAktivitasMahasiswa` |
| PERKULIAHAN | 32 | Kelas kuliah, jadwal, plotting KRS, rekap peserta | `DeleteKelasKuliah`, `DeleteKomponenEvaluasiKelas`, `DeleteMatkulKurikulum`, `DeletePeriodePerkuliahan` |
| DOSEN | 28 | Biodata dosen, penugasan homebase semester, aktivitas mengajar | `DeleteDosenPembimbing`, `DeleteDosenPengajarKelasKuliah`, `GetDetailBiodataDosen`, `ExportDataMengajarDosen` |
| KURIKULUM | 27 | Master mata kuliah prodi, bobot SKS, paket kurikulum & pemetaannya | `DeleteKurikulum`, `DeleteMataKuliah`, `DeleteSubstansiKuliah`, `ExportDataMatkulProdi` |
| REFERENSI | 35 | Tabel kamus standar nasional PDDikti sebagai referensi input | `GetAgama`, `GetAlatTransportasi`, `GetAllProdi`, `GetBentukPendidikan` |
| NILAI | 13 | Nilai angka/huruf mahasiswa dan skala konversi nilai | `DeleteRencanaEvaluasi`, `DeleteSkalaNilaiProdi`, `GetCountRencanaEvaluasi`, `GetCountSkalaNilaiProdi` |
| AKTIVITAS | 6 | Kegiatan non-kelas (MBKM, skripsi, KKN, lomba) dan konversi SKS | `DeleteAnggotaAktivitasKampusMerdeka`, `DeleteKonversiKampusMerdeka`, `GetCountKonversiKampusMerdeka`, `GetListKonversiKampusMerdeka` |
| AUTH & LAINNYA | 12 | Token sesi, metadata skema (`GetDictionary`), fungsi sistem | `DeleteRencanaPembelajaran`, `GetAllPT`, `GetCountRencanaPembelajaran`, `GetDataTerhapus` |
| REKAP | 1 | Rekapitulasi dan ekspor data pelaporan | `GetRekapLaporan` |
| GENERIC (disembunyikan UI) | 6 | Generic CRUD per tabel | lihat di bawah |

Pengelompokan kategori katalog tidak rapi: `Export*` dan `GetRekap*` tersebar di MHS/DOSEN/
PERKULIAHAN (REKAP hanya berisi `GetRekapLaporan`), Rencana Pembelajaran masuk LAINNYA, `GetAllPT`/
`GetProfilPT` masuk AUTH. Cari aksi berdasarkan **nama**, bukan kategori.

Indeks lengkap, aksi baru, dan peringatan kualitas contoh: `katalog-ws-v4.md`. Rincian per
aksi: `katalog-ws-v4/<kategori>.md`.

### Bentuk parameter

- **Baca daftar** — `filter` (potongan SQL `WHERE`, mis. `"id_prodi='…'"`), `order` (potongan
  `ORDER BY`, mis. `"nama asc"`), `limit`, `offset`. Kirim `limit`/`offset` sebagai integer
  (bentuk yang terverifikasi); contoh katalog kadang menulisnya sebagai string (`"5"`).
- **Tulis** — `Insert*`: `record`; `Update*`: `key` + `record`; `Delete*`: `key`.
- **Pengecualian:** `GetMonitoringAkademik*` memakai `filter` berupa **objek JSON**
  (`{"id_smt":"20252", …}`), bukan string SQL. `HitungTranskripAngkatan` memakai
  `key: {angkatan, id_prodi}`. `GetDictionary` memakai `fungsi`.

### Generic CRUD — jangan dipakai untuk menulis dari SIAKAD

`GetRecord`, `GetRecordset`, `GetCountRecordset`, `InsertRecord`, `UpdateRecord`,
`DeleteRecord` menerima nama **tabel** mentah (`"table": "bobot_nilai"`) dan menulis/membaca
baris langsung. Katalog UI menyembunyikannya. Risikonya: melewati validasi domain dan aturan
relasi yang dijalankan aksi bernama (`InsertKelasKuliah`, dst.), tidak memberi tahu sinkronisasi
dengan cara yang sama, dan mengikat SIAKAD ke skema tabel internal yang bisa berubah antarversi.
Untuk integrasi selalu pakai aksi bernama. Bila perlu untuk diagnosis baca-saja, verifikasi dulu
aksinya ada (`feeder.py exists GetRecordset`) — keluarga ini belum diverifikasi pada instalasi
3.1 yang diuji.

## Koreksi skill atas isi halaman

| Isi halaman | Kenyataan |
|---|---|
| Contoh `InsertKRSMahasiswa` (tab 3 Panduan) | Tidak ada. KRS = `InsertPesertaKelasKuliah` `{id_kelas_kuliah, id_registrasi_mahasiswa}` |
| Contoh `InsertNilai` (langkah 3 Webservice) | Tidak ada. Nilai = `UpdateNilaiPerkuliahanKelas` dengan `key {id_kelas_kuliah, id_registrasi_mahasiswa}` |
| `GetSkalaNilaiProdi`, `GetPeriodePerkuliahan`, `InsertPenugasanDosen`, `GetPengguna` di daftar WS panduan | Tidak ada; lihat tabel di `panduan-pelaporan.md` |
| "`error_code` 0 = sukses" | Benar, tetapi bukan bukti tersimpan; dua aksi menjawab 0 untuk baris yang tak pernah muncul (`perilaku.md` §3–4) |
| Contoh nilai di katalog | Ilustrasi; banyak melanggar validasi (lihat `katalog-ws-v4.md`) |
| Aksi tak dikenal | Halaman tidak menyebut: request **menggantung**, bukan error (`perilaku.md` §1) |
