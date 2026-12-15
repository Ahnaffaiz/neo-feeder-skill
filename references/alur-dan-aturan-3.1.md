# Alur pelaporan & aturan baru Neo Feeder 3.1

Versi operator (6 tahap menu, Checkpoint 1/2, perbaikan data & periode lampau Tipe 1/2/3)
ada di `panduan-pelaporan.md`. File ini fokus pada rantai ID yang dibutuhkan integrasi.

## Rantai ketergantungan

Tiap langkah butuh ID dari langkah di atasnya. Melompat = `error_code 15` atau error "tidak
ditemukan" yang tidak menyebut penyebab sebenarnya.

```
Referensi (wilayah, agama, jenis evaluasi, status mahasiswa, kategori kegiatan, …)
  └─ Profil PT  →  Program Studi  →  Semester / Periode pelaporan
       ├─ Mata Kuliah → Kurikulum → Matkul Kurikulum
       │                 └─ Rencana Pembelajaran (RPS) & Rencana Evaluasi  (per mata kuliah)
       ├─ Dosen + Penugasan Dosen        (umumnya tarik saja, tidak ditulis dari SIAKAD)
       └─ Biodata Mahasiswa → Riwayat Pendidikan  ⇒ id_registrasi_mahasiswa

AWAL SEMESTER
  Periode Perkuliahan → Kelas Kuliah → Dosen Pengajar Kelas → Peserta Kelas (KRS) → AKM awal

AKHIR SEMESTER
  Komponen Evaluasi Kelas → Nilai Komponen → Nilai Akhir (UpdateNilaiPerkuliahanKelas)
    → AKM diperbarui (IPS/IPK/SKS) → Aktivitas & Prestasi → Lulus/DO
```

Urutan hapus adalah kebalikannya **secara logika**, tetapi perhatikan: Neo Feeder mengizinkan
hapus induk dan ikut menghapus anaknya (lihat `perilaku.md` §8).

## Dua fase AKM

- **Awal semester:** AKM dikirim berisi status saja — `id_status_mahasiswa`, `biaya_kuliah_smt`,
  `id_pembiayaan`. `ips`/`ipk`/`sks_semester`/`total_sks` boleh kosong.
- **Akhir semester:** AKM diperbarui lengkap dengan IPS, IPK, SKS semester dan SKS total.

Domain `id_status_mahasiswa` berisi A (Aktif), C (Cuti), N (Non-aktif), G (Lulus… cek
`GetStatusMahasiswa` instalasi), M, U — kelulusan dilaporkan lewat `InsertMahasiswaLulusDO`,
bukan lewat status AKM.

## Aturan baru di versi 3.1 (dan dampaknya ke web service)

| § | Aturan | Dampak pada integrasi |
|---|---|---|
| 1.1 | Semua input tanggal diseragamkan `yyyy-mm-dd` | Kirim `yyyy-mm-dd` polos. Jangan kirim ISO ber-`Z` atau beroffset — nilai bisa dibaca sebagai instant dan tersimpan bergeser sehari. |
| 1.2 | Aturan jenis pendaftaran pada jenjang yang sama (RPL) | Putus studi & dikeluarkan boleh RPL; mengundurkan diri boleh RPL setelah jeda minimal 1 tahun (2 semester); mutasi **tidak** boleh RPL (hanya pindahan); lulus boleh RPL berupa transfer SKS ke jenjang berikutnya. |
| 1.3 | Lulus/DO wajib punya minimal 1 AKM dan riwayat pendidikan yang sudah tersinkronisasi | Lewat web service muncul sebagai `error_code 1306`. Pada data yang masih `status_sync: belum sync`, error ini bertahan walau AKM sudah ada. |
| 1.4 | Tanggal masuk mahasiswa tidak boleh lebih awal dari tanggal mulai semester | `tanggal_daftar` pada `InsertRiwayatPendidikanMahasiswa` harus ≥ `tanggal_mulai` semester `id_periode_masuk` (lihat `GetSemester`). |
| 1.5 | Nomor telepon dan email mahasiswa unik | Satu nomor/email tidak boleh dipakai dua mahasiswa. Jangan mengisi kolom ini dengan nilai placeholder yang sama untuk banyak baris. |
| 1.6 | Tampilan daftar mahasiswa lulus UKOM | Perubahan UI saja. |
| 1.7 | Pembacaan *expired date* pada jenis daftar & jenis keluar | Referensi yang sudah kedaluwarsa tetap boleh dipakai untuk data **bertanggal sebelum** tanggal kedaluwarsa. Jangan menyaring referensi hanya berdasarkan "masih aktif" saat memperbaiki data historis. |
| 1.8 | Aktivitas *Micro Credential* | Jenis aktivitas baru; pencatatannya mengikuti alur MBKM, termasuk konversi aktivitas ke SKS. |
| 2.1 | View Konversi Aktivitas Mahasiswa | Riwayat akademik dipisah jadi KRS, Nilai Transfer, dan Nilai Konversi. Tiga sumber SKS yang berbeda — jangan dijumlahkan dua kali saat menghitung total SKS. |
| 2.2 | Semester pada dashboard RPL | RPL transfer/perolehan SKS kini bersemester; pastikan `id_semester` ikut dilaporkan. |

## Cek periode sebelum menulis

`GetPeriode` mengembalikan satu baris per (prodi, periode pelaporan) berisi `periode_pelaporan`
dan `tipe_periode`. Menulis di luar periode yang dibuka → `error_code 116`, berapa pun benarnya
data. Periksa ini lebih dulu sebelum menduga ada bug.
