# Perilaku terukur Neo Feeder 3.1

Setiap baris di sini berasal dari panggilan nyata ke instalasi Neo Feeder (endpoint `sandbox2.php`),
bukan dari dokumentasi. Nomor error adalah nilai `error_code` yang benar-benar diterima.

## 1. Aksi tak dikenal = request menggantung

Memanggil `act` yang tidak ada **tidak** menghasilkan error. Server menerima koneksi dan tidak
pernah menjawab; klien baru berhenti saat timeout-nya sendiri habis. Dari 64 nama yang diuji,
63 menggantung dan 0 mengembalikan error.

Konsekuensi:
- **Setiap klien wajib memasang timeout.** Tanpa itu, satu salah ketik nama aksi menggantung worker.
- Gejala "sinkron jalan tapi tidak pernah selesai" hampir selalu nama aksi salah, bukan jaringan.
- Jangan pernah menebak nama aksi. Periksa dulu:
  `{"act":"GetDictionary","token":"…","fungsi":"<NamaAksi>"}` → `error_code 13` = tidak tersedia.

`GetDictionary` tanpa `fungsi` menjawab `error_code 400` ("Fungsi tidak boleh kosong"), bukan
daftar fungsi. Tidak ada aksi yang mengembalikan katalog lengkap; katalog instalasi ada di
halaman HTML `GET https://<host>/ws/<file>.php` (3.x) dan, di Neo Feeder 4.x, di halaman
`#/webservice` yang isinya bisa diambil tanpa login dengan `scripts/katalog_ws.py extract`.

**Pengecualian yang sudah terbukti:** `GetKurikulum` menjawab `error_code 13` pada `GetDictionary`
tetapi **berfungsi normal** saat dipanggil. Jadi `error_code 13` membuktikan "tidak ada entri
kamus", bukan selalu "aksi tidak ada" — bila aksi itu dipakai di kode yang sudah jalan, uji
langsung dengan timeout pendek sebelum menyimpulkan.

## 2. `error_code 15` bukan soal JSON

`{"error_code":15,"error_desc":"Ada kesalahan pada JSON yang dikirim"}` adalah **penolakan
generik**. JSON-nya sendiri valid. Penyebab yang sudah dibuktikan:

| Penyebab | Bukti |
|---|---|
| Field **wajib hilang** dari `record` | `InsertSubstansiKuliah` tanpa `id_prodi` → 15; dengan `id_prodi` → 0 |
| Baris induk tidak bisa di-resolve | `InsertMatkulKurikulum` dengan mata kuliah yang baru dibuat lewat WS → 15; dengan mata kuliah lama → 0 |
| Baris target sudah tidak ada | `DeletePesertaKelasKuliah` setelah kelasnya dihapus → 15 |
| Prasyarat domain belum ada | `InsertKomponenEvaluasiKelas` pada kelas yang belum punya komponen sama sekali → 15 |

Cara mendiagnosis: bandingkan `record` dengan `GetDictionary` field demi field, pastikan semua
`not null` terisi, lalu pastikan setiap ID induk benar-benar terbaca lewat `Get*`-nya.
Neo Feeder **tidak** menyebutkan field mana yang kurang pada error 15 — berbeda dengan error
bernomor spesifik (`402`, `1144`, `1181`, `1189`) yang menyebut namanya.

## 3. Insert bisa menjawab sukses untuk baris yang tidak pernah ada

Dua aksi terbukti menjawab `error_code 0` beserta ID baru, padahal barisnya **tidak pernah muncul**
di `Get*` dan tidak bisa dihapus:

| Aksi | Yang terjadi |
|---|---|
| `InsertSubstansiKuliah` | balas `0` + `id_substansi`; `GetListSubstansiKuliah` kosong, `Update` → `1160`, `Delete` → `112` |
| `InsertMatkulKurikulum` (ke kurikulum yang baru dibuat lewat WS) | balas `0` + kunci komposit; `GetMatkulKurikulum` kosong dan `GetCountMatkulKurikulum` = 0, tetapi Insert ulang → `630` "sudah ada", Delete → `112` |

Baris itu nyata di dalam database (duplikatnya ditolak) namun tak terjangkau lewat web service.

**Aturan:** setiap `Insert*` wajib diikuti **read-back** dengan filter natural key sebelum baris
ditandai `synced`. `error_code 0` saja bukan bukti. Baris yatim seperti ini tidak bisa dibereskan
lewat web service — perlu operator di aplikasi Neo Feeder.

## 4. Field asing di `record` membuat tulisan hilang diam-diam

`UpdateKurikulum` dikirim dengan dua field di luar kamus
(`jumlah_sks_mata_kuliah_wajib`, `jumlah_sks_mata_kuliah_pilihan`):
`error_code 0`, `nama_kurikulum` berubah, tetapi **seluruh field numerik tidak tersimpan**.
Dikirim ulang dengan persis field dari `GetDictionary`: semua nilai numerik tersimpan.

**Aturan:** kirim persis field yang ada di `GetDictionary`, tidak lebih. Menambahkan field
"untuk jaga-jaga" dapat membatalkan penyimpanan field lain tanpa pesan apa pun.

## 5. Beberapa field diterima lalu dibuang

Field berikut dikirim berisi, dibalas `error_code 0`, dan terbaca `null` sesudahnya:

- `InsertMataKuliah` / `UpdateMataKuliah`: `ada_sap`, `ada_silabus`, `ada_bahan_ajar`,
  `ada_acara_praktek`, `ada_diktat`
- `InsertKelasKuliah` / `UpdateKelasKuliah`: `kapasitas`
- `InsertKurikulum`: `jumlah_sks_mata_kuliah_wajib`, `jumlah_sks_mata_kuliah_pilihan` (turunan)

Jangan memakai field ini sebagai dasar perbandingan Check: selisihnya tidak akan pernah bisa
diselesaikan oleh Push mana pun.

## 6. `Update*` butuh record lengkap

`UpdateMataKuliah` hanya dengan `nama_mata_kuliah` → `error_code 402`
"Kode Mata kuliah tidak boleh kosong". Semua field `not null` harus ikut dikirim ulang pada
setiap Update. Pola aman: baca baris sekarang, gabungkan perubahan di atasnya, kirim utuh.

## 7. `UpdateKurikulum` mengabaikan `id_semester`

Dikirim `id_semester: "20262"` pada kurikulum yang `20261`: `error_code 0`, field lain berubah,
`id_semester` tetap `20261`. Periode berlaku kurikulum **tidak bisa dipindah** lewat web service.
Check yang membandingkan `id_semester` akan selamanya "pending" — perlakukan sebagai selisih
yang hanya bisa diperbaiki operator.

## 8. Hapus induk berhasil walaupun anaknya masih ada — dan ikut menghapus anaknya

| Uji | Hasil |
|---|---|
| `DeleteKelasKuliah` saat kelas masih punya peserta + dosen pengajar + nilai | `0` (berhasil) |
| `DeletePesertaKelasKuliah` sesudahnya | `15` |
| `DeleteBiodataMahasiswa` saat riwayat pendidikan + AKM masih ada | `0` (berhasil) |
| `DeleteRiwayatPendidikanMahasiswa` sesudahnya | `15` |
| `DeleteBiodataMahasiswa` diulang | `112` "Tidak ada data yang bisa dihapus" |

Artinya penghapusan **merambat ke bawah**, bukan ditolak. Jangan menganggap keberhasilan hapus
induk sebagai bukti tidak ada anak. Untuk pembatalan parsial, hapus anak lebih dulu secara
eksplisit dan verifikasi — begitu induk dihapus, anak-anaknya hilang tanpa catatan.

## 9. `filter` adalah SQL mentah

`filter` ditempel apa adanya ke klausa `WHERE`.

- `"1=1"` → valid, mengembalikan semua baris.
- Nama kolom salah → `error_code 121`, kadang membocorkan pesan PostgreSQL asli
  (`Perhaps you meant to reference the column "a.id_substansi".`).
- Kutip tunggal di dalam nilai (`nama='O'Brien'`) → `error_code 121`.

Selalu escape kutip tunggal sebelum menyusun filter, dan jangan pernah menyusun filter dari
input pengguna mentah.

`order`, `limit`, `offset` juga diteruskan ke SQL. `limit` wajib dipakai berpasangan dengan
`offset` sampai satu halaman berisi kurang dari `limit`; tanpa itu data terpotong diam-diam.

## 10. Periode pelaporan mengunci tulisan

`InsertPeriodePerkuliahan` / `UpdatePeriodePerkuliahan` untuk `20262` saat periode aktif `20261`
→ `error_code 116` "Periode data di luar periode aktif". Semester yang sama → `0`.

Cek `GetPeriode` (berisi `periode_pelaporan` dan `tipe_periode` per prodi) sebelum menyalahkan
data atau kode.

Semester yang sudah tutup hanya bisa ditulis lewat **Pembukaan Periode Lampau** yang disetujui
PDDIKTI-Admin (Tipe 1 histori, Tipe 2 transaksi perkuliahan, Tipe 3 klaim mahasiswa lampau);
hak aksesnya turun ke Feeder saat Sinkronisasi dan terbaca lewat `GetPeriodeLampau`. NIM, data
pokok mahasiswa, prodi/semester masuk, dan data Lulus/DO yang sudah tersinkron **tidak bisa**
diubah dari Feeder sama sekali. Rincian: `panduan-pelaporan.md` Tab 5.

**`InsertPeriodePerkuliahan` pada (prodi, semester) yang sudah ada bersifat no-op** — menjawab
`0` tanpa mengubah apa pun. Yang menimpa data lama adalah `UpdatePeriodePerkuliahan`, dan ia
menimpa **seluruh** kolom dengan isi `record`. Baca dulu baris lamanya bila hanya ingin mengubah
sebagian.

## 11. Aturan domain yang hanya muncul saat dipanggil

| Error | Aturan |
|---|---|
| `1306` | `InsertMahasiswaLulusDO` menuntut mahasiswa punya minimal satu AKM. Pada mahasiswa yang dibuat lewat WS dan belum tersinkron ke PDDikti pusat, error ini **tetap muncul walau AKM sudah dibuat** — statusnya masih `belum sync`. Lulus/DO praktis hanya bisa dilaporkan untuk mahasiswa yang riwayat & AKM-nya sudah sync. (Sesuai aturan Neo Feeder 3.1 §1.3.) |
| `1213` | `InsertNilaiTransferPendidikanMahasiswa` ditolak untuk mahasiswa ber-`id_jenis_daftar` = 1 (peserta didik baru). Nilai transfer hanya untuk pindahan/RPL. |
| `1242` | `id_kategori_kegiatan` pada `InsertBimbingMahasiswa` / `InsertUjiMahasiswa` harus salah satu id dari `GetKategoriKegiatan` (berupa angka 6 digit seperti `110500`), bukan urutan 1,2,3. |
| `1256` | Total `bobot_evaluasi` komponen satu kelas tidak boleh melebihi 100. |
| `196` | NIK ditolak bila mengandung angka berulang lebih dari 8 kali — data uji "9999…" selalu gagal. |
| `1144` | `nisn` wajib pada `InsertBiodataMahasiswa` walaupun `GetDictionary` menandainya opsional. |
| `277` | `InsertAnggotaAktivitasMahasiswa` menjawab "Mahasiswa sudah dinyatakan lulus" untuk mahasiswa yang **terbukti tidak lulus** (`id_jenis_keluar` null, tidak ada baris Lulus/DO). Pesan ini tidak bisa dipercaya sebagai diagnosis; penyebab sebenarnya belum teridentifikasi. |

## 12. `GetDictionary` tidak selalu benar

Tiga ketidakcocokan kamus vs instalasi yang sudah terbukti:

1. `SalinKomponenEvaluasiMatkul` — kamus menyebut `record[…]`, yang dijawab `error_code 108`.
   Bentuk `key[…]` diterima (lalu gagal/berhasil berdasarkan data).
2. `InsertBiodataMahasiswa` — `nisn` ditandai opsional, kenyataannya wajib (`1144`).
3. `GetKurikulum` — tidak ada entri kamus, tetapi aksinya berfungsi.

Kamus adalah titik awal yang baik, bukan kontrak. Yang mengikat adalah instalasi.

## 13. Format tanggal berbeda antara tulis dan baca

Tulis selalu `yyyy-mm-dd` (aturan Neo Feeder 3.1 §1.1). Pembacaan kembali tidak seragam:

- `GetDetailMataKuliah` → `2026-08-01T00:00:00.000Z`
- `GetDetailKelasKuliah`, `GetListRiwayatPendidikanMahasiswa` → `01-09-2026`
- `GetSemester` → `1999-12-31T17:00:00.000Z` untuk tanggal 2000-01-01 (ISO dengan pergeseran zona)

Normalisasi ke tanggal kalender sebelum membandingkan; membandingkan string mentah akan
melaporkan selisih palsu.

## 14. Bentuk respons

- Sukses selalu `{"error_code":0,"error_desc":"","data":…}`. Sebagian aksi menambah `jumlah`.
- `Get*` → `data` berupa **array**, termasuk aksi `GetDetail*`.
- `Insert*`/`Update*`/`Delete*` → `data` berupa **objek** berisi kunci baris (`{"id_matkul":"…"}`),
  atau kunci komposit (`{"id_kelas_kuliah":"…","id_registrasi_mahasiswa":"…"}`).
- `GetCount*` → `data` berupa **string** angka (`"52"`), bukan integer.
- `error_code` bisa datang sebagai string. Normalisasi ke integer satu kali setelah decode.

## 15. `status_sync`

Banyak `Get*` menyertakan `status_sync` (`"belum sync"` / `"sudah sync"`). Itu status sinkronisasi
**Neo Feeder lokal ke PDDikti pusat**, bukan status sinkronisasi SIAKAD ke Feeder. Baris yang baru
ditulis lewat web service selalu `belum sync`, dan beberapa validasi (mis. Lulus/DO) hanya
menerima data yang sudah `sudah sync`.

## 16. Kode penolakan akses (dari halaman Webservice 4.x)

| `error_code` | Arti | Tindakan |
|---|---|---|
| `12` | Username/password salah pada `GetToken` (terukur) | Periksa kredensial akun Feeder |
| `100` | Token tidak valid (menurut halaman Webservice) | Ambil token baru dengan `GetToken` |
| `105` | Token kedaluwarsa (terukur) | Ambil token baru, ulangi **sekali** |
| `106` | Hak akses tidak sesuai (menurut halaman Webservice) | Akun tidak berhak atas aksi/prodi itu; cek hak akses WS Live/Sandbox di `#/pengaturan/pengguna` |
| `403` | Whitelist IP berisi entri dan IP pemanggil tidak diizinkan | Daftarkan IP **egress** server SIAKAD berstatus Aktif di `#/webservice/whitelist`, atau kosongkan tabel. Kegagalan DNS/pembacaan aturan juga menolak (gagal-tertutup) |

`100`, `106`, dan `403` diambil dari dokumentasi halaman, belum dipicu dalam pengujian skill ini.
