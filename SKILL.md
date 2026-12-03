---
name: neo-feeder-3.1
description: Use when working with the PDDikti Neo Feeder 3.1 web service or a SIAKAD integration with it — building, debugging or reviewing sinkronisasi/pelaporan code, choosing an `act`, shaping a `record`/`key`/`filter`, reading an `error_code` (15, 105, 116, 121, 1306, …), mapping Feeder columns and IDs (id_mahasiswa vs id_registrasi_mahasiswa, id_semester YYYYT), or when a sync hangs, writes silently fail, or an Insert reports success but the row never appears. Also use for terms Neo Feeder, PDDikti, Feeder, Dikti, KRS, kelas kuliah, AKM, nilai komponen, kurikulum, RPS, lulus/DO, MBKM.
---

# Neo Feeder 3.1 (PDDikti)

Neo Feeder adalah aplikasi pelaporan pendidikan tinggi milik Kemdiktisaintek. SIAKAD kampus
berbicara dengannya lewat **satu endpoint HTTP POST**; aksi ditentukan field `act`.

Seluruh isi skill ini **diverifikasi terhadap instalasi nyata** (223 aksi dipetakan lewat
`GetDictionary`, 139 aksi baca dipanggil, 95 aksi dipanggil penuh termasuk siklus
Insert → Get → Update → Delete). Bila ada yang tidak cocok dengan instalasi yang dihadapi,
**instalasi itu yang benar** — verifikasi dengan `scripts/feeder.py`, lalu sampaikan
ketidakcocokannya kepada pengguna.

## Empat model mental

**1. Feeder adalah database berjenjang, bukan API bebas.** Hampir semua entitas mensyaratkan
induknya sudah ada dan ber-ID Feeder. Urutan sinkronisasi adalah **syarat, bukan preferensi**.

**2. Feeder pemilik ID, SIAKAD pemilik isi.** Jangan jadikan ID Feeder primary key lokal, dan
jangan pernah menyusun ID sendiri — selalu ambil dari respons `Insert*` atau `Get*`.

**3. `error_code 0` bukan bukti tulisan tersimpan.** Field asing membuat seluruh grup field
numerik hilang diam-diam; dua aksi menjawab sukses untuk baris yang tak pernah terbaca. Setiap
tulisan wajib dibaca ulang.

**4. Periode pelaporan bisa terkunci.** Data yang benar tetap ditolak (`116`) bila periodenya
tutup. Cek `GetPeriode` sebelum mencurigai kode.

## Protokol

```
POST https://<host>/ws/live2.php        # sandbox2.php untuk uji coba — selalu uji di sandbox
Content-Type: application/json
```

```jsonc
{ "act": "GetToken", "username": "...", "password": "..." }
// → {"error_code":0,"data":{"token":"..."}}        salah kredensial → error_code 12

{ "act": "GetListMahasiswa", "token": "...", "filter": "", "order": "", "limit": 500, "offset": 0 }
{ "act": "InsertMataKuliah", "token": "...", "record": { /* kolom */ } }
{ "act": "UpdateMataKuliah", "token": "...", "key": { "id_matkul": "..." }, "record": { /* LENGKAP */ } }
{ "act": "DeleteMataKuliah", "token": "...", "key": { "id_matkul": "..." } }
```

- Sukses hanya `error_code 0`. Nilainya **bisa berupa string** — normalisasi ke integer sekali,
  tepat setelah decode.
- `105` = token kedaluwarsa → ambil token baru, ulangi **sekali**.
- `Get*` mengembalikan `data` berupa array (termasuk `GetDetail*`); `Insert/Update/Delete`
  mengembalikan objek kunci; `GetCount*` mengembalikan **string** angka.
- `filter` adalah potongan SQL `WHERE` mentah: `"id_prodi = 'uuid' and id_semester = '20261'"`.
  Escape kutip tunggal; kolom salah → `error_code 121` dan pesan PostgreSQL ikut bocor.
- `limit`/`offset` wajib diulang sampai satu halaman < `limit`. Kegagalan satu halaman =
  **gagalkan seluruh pengambilan**; data separuh lebih berbahaya daripada kegagalan.

## Enam jebakan yang paling mahal

1. **Aksi tak dikenal tidak menjawab — request menggantung sampai timeout klien.** Bukan error.
   Pasang timeout di setiap panggilan. Periksa nama aksi dengan
   `{"act":"GetDictionary","token":"…","fungsi":"<NamaAksi>"}` → `error_code 13` = tidak ada entri
   kamus (belum tentu aksinya tidak ada — `GetKurikulum` menjawab `13` tapi berfungsi).
2. **`error_code 15` "Ada kesalahan pada JSON yang dikirim" bukan soal JSON.** Itu penolakan
   generik dengan empat penyebab terbukti: **field wajib hilang**, induk tak bisa di-resolve,
   baris target sudah tidak ada, atau prasyarat domain belum ada. Feeder tidak menyebutkan
   field mana.
3. **Field asing di `record` dibuang diam-diam dan bisa membatalkan penyimpanan field lain**
   walau dibalas `error_code 0`. Kirim persis field dari `GetDictionary`, tidak lebih.
4. **`Update*` butuh record lengkap.** Field wajib yang tidak ikut → ditolak (`402`, `1181`, …).
   Pola aman: baca baris sekarang, tempel perubahan, kirim utuh.
5. **Hapus induk berhasil walau anaknya masih ada, dan ikut menghapus anaknya.** Kelas dengan
   peserta, biodata dengan riwayat — semuanya terhapus senyap.
6. **Sebagian `Insert*` menjawab sukses untuk baris yang tidak pernah terbaca** dan tidak bisa
   dihapus. Selalu read-back dengan natural key sebelum menandai `synced`.

## Semantik ID

| ID | Dibuat oleh | Dipakai untuk |
|---|---|---|
| `id_mahasiswa` | `InsertBiodataMahasiswa` | Orangnya — deteksi duplikat, membuat riwayat |
| `id_registrasi_mahasiswa` | `InsertRiwayatPendidikanMahasiswa` | **Hampir semua transaksi akademik**: peserta kelas, nilai, AKM, aktivitas, lulus/DO |
| `id_dosen` vs `id_registrasi_dosen` | master vs `GetListPenugasanDosen` | Mengajar/membimbing/menguji memakai **`id_registrasi_dosen`** |
| `id_semester` | referensi | `YYYYT`: `20261` = 2026/2027 Ganjil, `20262` = Genap. Satu tahun ajaran berisi 2–3 semester |

Simpan `id_mahasiswa` **dan** `id_registrasi_mahasiswa`. Hanya salah satu membuat transaksi atau
deteksi duplikat mustahil.

## Aksi yang paling sering dipakai

Katalog lengkap 223 aksi ada di `references/aksi.md`.

| Domain | Aksi |
|---|---|
| Umum | `GetToken`, `GetDictionary`, `GetProfilPT`, `GetPeriode`, `GetSemester`, `GetProdi`, `GetDataTerhapus` |
| Mahasiswa | `GetListMahasiswa`, `Insert/Update/DeleteBiodataMahasiswa`, `Insert/Update/DeleteRiwayatPendidikanMahasiswa`, `GetListRiwayatPendidikanMahasiswa` |
| Mata kuliah & kurikulum | `GetListMataKuliah`, `GetDetailMataKuliah`, `Insert/Update/DeleteMataKuliah`, `GetListKurikulum`, `GetKurikulum`, `Insert/Update/DeleteKurikulum`, `GetMatkulKurikulum`, `Insert/Update/DeleteMatkulKurikulum` |
| RPS & rencana evaluasi | `Insert/Update/DeleteRencanaPembelajaran`, `Insert/Update/DeleteRencanaEvaluasi` |
| Kelas | `GetListKelasKuliah`, `GetDetailKelasKuliah`, `Insert/Update/DeleteKelasKuliah`, `GetPerhitunganSKS` |
| Dosen | `GetListDosen`, `GetListPenugasanDosen`, `Get/Insert/Update/DeleteDosenPengajarKelasKuliah` |
| KRS & nilai | `GetPesertaKelasKuliah`, `Insert/DeletePesertaKelasKuliah`, `UpdateNilaiPerkuliahanKelas`, `GetDetailNilaiPerkuliahanKelas` |
| Komponen evaluasi | `GetListKomponenEvaluasiKelas`, `Insert/UpdateKomponenEvaluasiKelas`, `DeleteKomponenEvaluasiKelas`, `UpdateNilaiPerkuliahanKelasKomponenEvaluasi`, `SalinKomponenEvaluasiMatkul` |
| AKM | `GetListPerkuliahanMahasiswa`, `Insert/Update/DeletePerkuliahanMahasiswa` |
| Aktivitas & MBKM | `Insert/Update/DeleteAktivitasMahasiswa`, `Insert/DeleteAnggotaAktivitasMahasiswa`, `Insert/Update/DeleteBimbingMahasiswa`, `Insert/Update/DeleteUjiMahasiswa`, `Insert/Update/DeleteKonversiKampusMerdeka` |
| Kelulusan | `Insert/Update/DeleteMahasiswaLulusDO` |

**Jangan mengarang nama aksi** — penamaannya tidak konsisten (`GetList…`, `GetDetail…`, `Get…`,
`Salin…`), dan nama karangan membuat request menggantung, bukan gagal.

Tidak ada di instalasi yang diuji: seluruh keluarga `*MBKMFlagship`, `GetListProdi`,
`GetListSemester`, `GetDetail*` untuk entitas tanpa varian Detail.

## Memeriksa instalasi nyata

```bash
export FEEDER_URL=https://host/ws/sandbox2.php FEEDER_USER=... FEEDER_PASS=...
python3 scripts/feeder.py ping                     # cek koneksi
python3 scripts/feeder.py catalog                  # daftar aksi instalasi ini
python3 scripts/feeder.py exists InsertKelasKuliah # ada / tidak ada
python3 scripts/feeder.py dict InsertKelasKuliah   # skema request & response
python3 scripts/feeder.py page GetProdi            # paginasi penuh yang benar
```

Satu panggilan `Get*` lebih akurat daripada menebak bentuk data.

## Koleksi Postman

`assets/NeoFeeder-3.1.postman_collection.json` — 223 request dalam 17 folder, lengkap dengan
tabel field request/response per aksi, test script penyimpan token, dan 95 contoh
request/response nyata. Pasangannya `assets/NeoFeeder-3.1.postman_environment.json`.

## Kapan membuka referensi

Halaman ini cukup untuk sebagian besar pertanyaan. Buka file di bawah hanya bila spesifik
dibutuhkan.

| File | Buka bila |
|---|---|
| `references/aksi.md` | Butuh aksi di luar tabel di atas, atau ingin tahu bentuk parameternya (`key`/`record`/`filter`) |
| `references/skema-data.md` | Butuh nama kolom, tipe PostgreSQL, wajib/opsional, peta relasi antar-ID, atau kolom yang benar-benar dikembalikan `Get*` |
| `references/perilaku.md` | Ada yang gagal, hilang diam-diam, atau menggantung; butuh arti sebuah `error_code`; ingin tahu ketidakcocokan `GetDictionary` vs instalasi |
| `references/alur-dan-aturan-3.1.md` | Menyusun urutan pelaporan satu semester, atau butuh aturan baru versi 3.1 (tanggal, RPL, Lulus/DO, keunikan telepon/email, Micro Credential) |
| `references/integrasi-siakad.md` | Menulis atau menilai kode integrasi: Pull/Push/Check, status per baris, idempotensi, antrian |
