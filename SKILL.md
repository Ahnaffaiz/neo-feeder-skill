---
name: neo-feeder-3.1
description: Use when building, reviewing, testing or auditing a SIAKAD against PDDikti Neo Feeder (3.x or 4.x) — sinkronisasi/pelaporan code, choosing an `act`, shaping `record`/`key`/`filter`, reading an `error_code` (15, 100, 105, 106, 116, 121, 403, 1306, …), mapping IDs (id_mahasiswa vs id_registrasi_mahasiswa, id_semester YYYYT), or when a sync hangs, writes silently fail, or an Insert reports success but the row never appears. Also use for the reporting workflow itself: urutan input/alur pelaporan, Checkpoint 1/2 PDDIKTI, validasi feeder, pembukaan periode lampau (Tipe 1/2/3), PDDIKTI-Admin corrections, whitelist IP web service, and terms Neo Feeder, PDDikti, Feeder, Dikti, KRS, kelas kuliah, AKM, nilai komponen, kurikulum, RPS, lulus/DO, MBKM, monitoring akademik.
---

# Neo Feeder (PDDikti) — pelaporan & web service

Neo Feeder adalah aplikasi pelaporan pendidikan tinggi milik Kemdiktisaintek yang dipasang di
kampus. Operator menginput lewat UI-nya; SIAKAD berbicara dengannya lewat **satu endpoint HTTP
POST** dengan field `act`. Data baru sampai ke PDDikti pusat setelah **Sinkronisasi** di aplikasi.

## Sumber & tingkat kepercayaan

| Sumber | Isi | Kepercayaan |
|---|---|---|
| Instalasi **3.1** sandbox (223 aksi dipetakan, 139 baca dipanggil, 95 dipanggil penuh Insert→Get→Update→Delete) | `aksi.md`, `skema-data.md`, `perilaku.md`, koleksi Postman | **Terukur** |
| Halaman **Panduan & Alur Input** dan **Webservice** Neo Feeder **v4.0.0** (db 3.55), diekstrak utuh dari bundle UI | `panduan-pelaporan.md`, `panduan-webservice.md`, `katalog-ws-v4*` (247 aksi) | **Dokumentasi resmi** — kadang keliru, lihat koreksi |

Bila dokumentasi dan pengukuran bertentangan, **pengukuran menang**. Bila instalasi yang
dihadapi bertentangan dengan keduanya, **instalasi itu yang benar** — verifikasi dengan
`scripts/feeder.py` dan sampaikan ketidakcocokannya. Versi instalasi tanpa login:
`GET https://<host>/ws/user/app_detail` → `app_version`, `db_version`.

## Empat model mental

**1. Feeder adalah database berjenjang, bukan API bebas.** Hampir semua entitas mensyaratkan
induknya sudah ada dan ber-ID Feeder. Panduan resmi menyusunnya jadi 6 tahap berurutan.
Urutan sinkronisasi adalah **syarat, bukan preferensi**.

**2. Feeder pemilik ID, SIAKAD pemilik isi.** Jangan jadikan ID Feeder primary key lokal, dan
jangan pernah menyusun ID sendiri — selalu ambil dari respons `Insert*` atau `Get*`.

**3. `error_code 0` bukan bukti tulisan tersimpan.** Field asing membuat seluruh grup field
numerik hilang diam-diam; dua aksi menjawab sukses untuk baris yang tak pernah terbaca. Setiap
tulisan wajib dibaca ulang.

**4. Semester punya pemilik waktu.** Periode yang sudah tutup menolak tulisan (`116`) walau data
benar; membukanya butuh persetujuan PDDIKTI-Admin (periode lampau Tipe 1/2/3). Sebagian data
— NIM, data pokok mahasiswa, prodi/semester masuk, Lulus/DO yang sudah tersinkron — **tidak
pernah** bisa diubah dari Feeder.

## Alur pelaporan satu semester (ringkas)

| Tahap | Isi | Menu UI |
|---|---|---|
| 1 | Skala nilai per prodi, periode perkuliahan & daya tampung | Skala Nilai, Periode Perkuliahan, Pengaturan Periode |
| 2 | Penugasan dosen (tarik dari pusat), mata kuliah, kurikulum & pemetaan MK | Penugasan Dosen, Mata Kuliah, Kurikulum |
| 3 | Biodata & riwayat pendidikan mahasiswa baru/pindahan | Daftar Mahasiswa |
| 4 | Kelas, dosen pengajar, peserta kelas (KRS), aktivitas MBKM | Kelas Perkuliahan, Aktivitas Mahasiswa |
| 5 | Nilai akhir, konversi MBKM, hitung AKM (IPS/IPK/SKS) | Nilai Perkuliahan, Hitung AKM, Konversi Aktivitas |
| 6 | Lulus/DO, transkrip angkatan, cek checkpoint, Validasi Feeder, Sinkronisasi | Mahasiswa Lulus/DO, Rekap Checkpoint, Validasi Feeder, Sinkronisasi |

- **Checkpoint 1 — maks. 2 bulan sejak awal kuliah:** periode & daya tampung, mahasiswa baru
  lengkap (NIK, ibu kandung), penugasan dosen, kelas + dosen + KRS **100%**, AKM awal.
- **Checkpoint 2 — setelah semester berakhir:** semua nilai terisi (tanpa K/T), AKM dihitung
  ulang, aktivitas & konversi, lulus/DO (nomor ijazah/PIN), Validasi Feeder, Sinkronisasi 100%.

Rincian per menu, aturan isian, dan klasifikasi perbaikan data: `references/panduan-pelaporan.md`.

## Perbaikan data — tiga jalur

| Jalur | Data |
|---|---|
| Kapan saja di Feeder | Skala nilai, mata kuliah, substansi MK, kurikulum, pemetaan MK-kurikulum |
| Pembukaan periode lampau (Tipe 1 histori; Tipe 2 transaksi: kelas, KRS, nilai, AKM, aktivitas, daya tampung, nilai transfer; Tipe 3 klaim mahasiswa lampau) | Semua transaksi semester yang sudah tutup |
| Hanya portal PDDIKTI-Admin | NIM, data pokok (nama, NIK, TTL, ibu kandung), Lulus/DO, mahasiswa baru periode lampau |

Prodi/semester masuk salah: **hapus histori (Tipe 1) → ajukan pengganti di PDDIKTI-Admin →
klaim (Tipe 3)**. Tombol "update riwayat pendidikan" di SIAKAD bukan jalan keluarnya.

## Protokol

```
POST https://<host>/ws/live2.php        # sandbox2.php untuk uji coba — selalu uji di sandbox
Content-Type: application/json
```

```jsonc
{ "act": "GetToken", "username": "...", "password": "..." }
// → {"error_code":0,"error_desc":"","data":{"token":"<JWT>"}}    salah kredensial → 12

{ "act": "GetListMahasiswa", "token": "...", "filter": "", "order": "", "limit": 500, "offset": 0 }
{ "act": "InsertMataKuliah", "token": "...", "record": { /* kolom */ } }
{ "act": "UpdateMataKuliah", "token": "...", "key": { "id_matkul": "..." }, "record": { /* LENGKAP */ } }
{ "act": "DeleteMataKuliah", "token": "...", "key": { "id_matkul": "..." } }
```

- Sukses hanya `error_code 0`. Nilainya **bisa berupa string** — normalisasi ke integer sekali,
  tepat setelah decode.
- Akses: `105` token kedaluwarsa → token baru, ulangi **sekali**; `100` token tidak valid;
  `106` hak akses tidak sesuai; `403` IP tidak ada di whitelist (whitelist berisi entri →
  hanya IP/domain **Aktif** yang lolos; localhost selalu lolos; gagal DNS = tetap ditolak).
- `Get*` mengembalikan `data` berupa array (termasuk `GetDetail*`); `Insert/Update/Delete`
  mengembalikan objek kunci; `GetCount*` mengembalikan **string** angka.
- `filter` adalah potongan SQL `WHERE` mentah: `"id_prodi = 'uuid' and id_semester = '20261'"`.
  Escape kutip tunggal; kolom salah → `error_code 121` dan pesan PostgreSQL ikut bocor.
  Pengecualian: `GetMonitoringAkademik*` (4.x) memakai `filter` berupa **objek JSON**.
- `limit`/`offset` wajib diulang sampai satu halaman < `limit`. Kegagalan satu halaman =
  **gagalkan seluruh pengambilan**; data separuh lebih berbahaya daripada kegagalan.

## Tujuh jebakan yang paling mahal

1. **Aksi tak dikenal tidak menjawab — request menggantung sampai timeout klien.** Bukan error.
   Pasang timeout di setiap panggilan. Periksa nama aksi dengan
   `{"act":"GetDictionary","token":"…","fungsi":"<NamaAksi>"}` → `error_code 13` = tidak ada entri
   kamus (belum tentu aksinya tidak ada — `GetKurikulum` menjawab `13` tapi berfungsi).
2. **Dokumentasi resmi memakai nama aksi yang tidak ada.** Panduan 4.x mencontohkan
   `InsertKRSMahasiswa` (yang benar `InsertPesertaKelasKuliah`), `InsertNilai`
   (`UpdateNilaiPerkuliahanKelas`), `GetSkalaNilaiProdi` (`GetListSkalaNilaiProdi`),
   `GetPeriodePerkuliahan` (`GetListPeriodePerkuliahan`), `InsertPenugasanDosen` dan
   `GetPengguna` (tidak ada). Contoh nilai di katalog juga melanggar validasi. Jangan menyalin
   dari halaman tanpa mencocokkan ke `aksi.md`/`katalog-ws-v4.md`.
3. **`error_code 15` "Ada kesalahan pada JSON yang dikirim" bukan soal JSON.** Itu penolakan
   generik: **field wajib hilang**, induk tak bisa di-resolve, baris target sudah tidak ada, atau
   prasyarat domain belum ada. Feeder tidak menyebutkan field mana.
4. **Field asing di `record` dibuang diam-diam dan bisa membatalkan penyimpanan field lain**
   walau dibalas `error_code 0`. Kirim persis field dari `GetDictionary`, tidak lebih.
5. **`Update*` butuh record lengkap.** Field wajib yang tidak ikut → ditolak (`402`, `1181`, …).
   Pola aman: baca baris sekarang, tempel perubahan, kirim utuh.
6. **Hapus induk berhasil walau anaknya masih ada, dan ikut menghapus anaknya.** Kelas dengan
   peserta, biodata dengan riwayat — semuanya terhapus senyap.
7. **Sebagian `Insert*` menjawab sukses untuk baris yang tidak pernah terbaca** dan tidak bisa
   dihapus. Selalu read-back dengan natural key sebelum menandai `synced`.

## Semantik ID

| ID | Dibuat oleh | Dipakai untuk |
|---|---|---|
| `id_mahasiswa` | `InsertBiodataMahasiswa` | Orangnya — deteksi duplikat, membuat riwayat |
| `id_registrasi_mahasiswa` | `InsertRiwayatPendidikanMahasiswa` | **Hampir semua transaksi akademik**: peserta kelas, nilai, AKM, aktivitas, lulus/DO |
| `id_dosen` vs `id_registrasi_dosen` | master vs `GetListPenugasanDosen` | Mengajar/membimbing/menguji memakai **`id_registrasi_dosen`** |
| `id_semester` | referensi | `YYYYT`: `20261` = 2026/2027 Ganjil, `20262` = Genap, `20263` = Pendek |

Simpan `id_mahasiswa` **dan** `id_registrasi_mahasiswa`. Hanya salah satu membuat transaksi atau
deteksi duplikat mustahil.

## Aksi yang paling sering dipakai

Katalog 223 aksi terverifikasi: `references/aksi.md`. Katalog 247 aksi v4.x (24 baru):
`references/katalog-ws-v4.md`.

| Domain | Aksi |
|---|---|
| Umum | `GetToken`, `GetDictionary`, `GetProfilPT`, `GetPeriode`, `GetPeriodeLampau`, `GetSemester`, `GetProdi`, `GetDataTerhapus` |
| Mahasiswa | `GetListMahasiswa`, `Insert/Update/DeleteBiodataMahasiswa`, `Insert/Update/DeleteRiwayatPendidikanMahasiswa`, `GetListRiwayatPendidikanMahasiswa` |
| Mata kuliah & kurikulum | `GetListMataKuliah`, `GetDetailMataKuliah`, `Insert/Update/DeleteMataKuliah`, `GetListKurikulum`, `GetKurikulum`, `Insert/Update/DeleteKurikulum`, `GetMatkulKurikulum`, `Insert/Update/DeleteMatkulKurikulum` |
| Skala nilai & periode | `GetListSkalaNilaiProdi`, `Insert/Update/DeleteSkalaNilaiProdi`, `GetListPeriodePerkuliahan`, `Insert/UpdatePeriodePerkuliahan` |
| RPS & rencana evaluasi | `Insert/Update/DeleteRencanaPembelajaran`, `Insert/Update/DeleteRencanaEvaluasi` |
| Kelas | `GetListKelasKuliah`, `GetDetailKelasKuliah`, `Insert/Update/DeleteKelasKuliah`, `GetPerhitunganSKS` |
| Dosen | `GetListDosen`, `GetListPenugasanDosen`, `Get/Insert/Update/DeleteDosenPengajarKelasKuliah` |
| KRS & nilai | `GetPesertaKelasKuliah`, `Insert/DeletePesertaKelasKuliah`, `UpdateNilaiPerkuliahanKelas`, `GetDetailNilaiPerkuliahanKelas` |
| Komponen evaluasi | `GetListKomponenEvaluasiKelas`, `Insert/UpdateKomponenEvaluasiKelas`, `DeleteKomponenEvaluasiKelas`, `UpdateNilaiPerkuliahanKelasKomponenEvaluasi`, `SalinKomponenEvaluasiMatkul` |
| AKM | `GetListPerkuliahanMahasiswa`, `Insert/Update/DeletePerkuliahanMahasiswa` |
| Aktivitas & MBKM | `Insert/Update/DeleteAktivitasMahasiswa`, `Insert/DeleteAnggotaAktivitasMahasiswa`, `Insert/Update/DeleteBimbingMahasiswa`, `Insert/Update/DeleteUjiMahasiswa`, `Insert/Update/DeleteKonversiKampusMerdeka` |
| Kelulusan & transkrip | `Insert/Update/DeleteMahasiswaLulusDO`, `HitungTranskripAngkatan`, `GetTranskripMahasiswa` |
| Rekap & checkpoint | `GetRekapLaporan`, `GetRekapKRSMahasiswa`, `GetRekapIPSMahasiswa` |
| Baru di 4.x (verifikasi dulu) | `GetMonitoringAkademikSummary/List`, `ResyncMahasiswaLulusDO`, `Restore{BiodataMahasiswa,RiwayatPendidikanMahasiswa,PrestasiMahasiswa,AjarDosen}`, `KlaimMahasiswaLampau` |

**Jangan mengarang nama aksi** — penamaannya tidak konsisten (`GetList…`, `GetDetail…`, `Get…`,
`Salin…`), dan nama karangan membuat request menggantung, bukan gagal. Generic CRUD 4.x
(`InsertRecord`/`UpdateRecord`/`DeleteRecord` dengan `table`) melewati validasi domain — jangan
dipakai untuk menulis dari SIAKAD.

## Alat

```bash
export FEEDER_URL=https://host/ws/sandbox2.php FEEDER_USER=... FEEDER_PASS=...
python3 scripts/feeder.py ping                     # cek koneksi
python3 scripts/feeder.py catalog                  # daftar aksi instalasi ini
python3 scripts/feeder.py exists InsertKelasKuliah # ada / tidak ada
python3 scripts/feeder.py dict InsertKelasKuliah   # skema request & response
python3 scripts/feeder.py page GetProdi            # paginasi penuh yang benar

python3 scripts/cek_aksi.py /path/ke/siakad        # nama act di kode yang tidak ada (tanpa kredensial)
python3 scripts/katalog_ws.py extract https://host out/   # tarik ulang katalog & panduan 4.x tanpa login
python3 scripts/katalog_ws.py render out/ws-catalog.json references/katalog-ws-v4
```

Satu panggilan `Get*` lebih akurat daripada menebak bentuk data. Koleksi Postman
`assets/NeoFeeder-3.1.postman_collection.json` berisi 223 request beserta 95 contoh nyata.

## Kapan membuka referensi

| File | Buka bila |
|---|---|
| `references/panduan-pelaporan.md` | Butuh urutan input, fungsi/aturan sebuah menu UI, isi Checkpoint 1/2, cara memperbaiki data semester lampau (Tipe 1/2/3, syarat dokumen), atau apa yang hanya bisa lewat PDDIKTI-Admin |
| `references/panduan-webservice.md` | Menyiapkan koneksi WS: endpoint Live/Sandbox, whitelist IP & `403`, format respons, contoh kode resmi dan kekurangannya, API tester, Generic CRUD |
| `references/uji-kesesuaian.md` | **Menilai/menguji SIAKAD** (yang ada atau baru) terhadap kebutuhan & alur Neo Feeder — daftar periksa berbukti |
| `references/katalog-ws-v4.md` + `katalog-ws-v4/<kategori>.md` | Aksi tidak ada di `aksi.md`, butuh parameter/contoh dari katalog 4.x, atau ragu apakah nama aksi ada |
| `references/aksi.md` | Bentuk parameter (`key`/`record`/`filter`) 223 aksi terverifikasi |
| `references/skema-data.md` | Nama kolom, tipe PostgreSQL, wajib/opsional, peta relasi ID, kolom yang benar-benar dikembalikan `Get*` |
| `references/perilaku.md` | Ada yang gagal, hilang diam-diam, menggantung, atau butuh arti sebuah `error_code` |
| `references/alur-dan-aturan-3.1.md` | Rantai ID antar-entitas, dua fase AKM, aturan baru 3.1 (tanggal, RPL, keunikan telepon/email, Micro Credential) |
| `references/integrasi-siakad.md` | Menulis atau menilai kode integrasi: Pull/Push/Check, status per baris, idempotensi, antrian |
