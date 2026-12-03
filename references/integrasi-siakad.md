# Pola integrasi SIAKAD ⇄ Neo Feeder

## Tiga operasi terpisah per modul

Setiap modul sinkronisasi menyediakan **Tarik (Pull)**, **Kirim (Push)**, dan **Periksa (Check)**
sebagai aksi terpisah. Jangan menggabungkan arah sinkronisasi dalam satu tombol atau satu job.

| Operasi | Tanggung jawab |
|---|---|
| **Pull** | Baca Feeder → tulis lokal. Memetakan semua field yang didukung, idempoten, memakai paginasi penuh, menyimpan ID Feeder dan error secara eksplisit. |
| **Push** | Baca lokal → tulis Feeder. Sama syaratnya. ID lokal kosong → `Insert`, sudah ada → `Update`. |
| **Check** | Membandingkan data termapping yang sudah dinormalisasi di kedua arah. **Read-only** terhadap data domain; hanya menulis hasil pemeriksaan. Menyimpan selisih per field dan menetapkan `synced` / `pending` / `failed` dari hasil perbandingan. |

## Status per baris, bukan global

Minimal per baris: kolom ID Feeder, status (`pending`/`synced`/`failed`), pesan error terakhir.
Bila satu baris ikut dua proses berbeda (peserta kelas lalu nilai), pakai **kolom status terpisah**
— satu kolom akan saling menimpa dan menyembunyikan kegagalan.

## Idempotensi

Sinkronisasi pasti diulang. Perlakukan error duplikat (`630` dan sejenisnya) sebagai kondisi
**pulih**: cari ID lewat `Get*` dengan natural key, simpan, lanjutkan — bukan kegagalan fatal.
Ini sering terjadi pada mahasiswa yang sudah terdaftar dari PT lain.

## Read-back wajib

`error_code 0` bukan bukti baris tersimpan (lihat `perilaku.md` §3 dan §4). Push baru boleh
menandai baris `synced` setelah membacanya kembali lewat `Get*` dan mencocokkan isinya.
Perbandingan dilakukan atas data yang **sudah dinormalisasi** (tanggal, desimal `numeric(5,2)`,
null lokal = `0.00`), bukan string mentah.

## Antrian, bukan request HTTP

Panggilan Feeder lambat dan bisa timeout; satu nama aksi salah menggantung selamanya. Jalankan
lewat antrian dengan timeout eksplisit per panggilan. Konsekuensinya **worker antrian wajib
berjalan** — ini penyebab nomor satu keluhan "sinkron tidak jalan padahal tidak ada error".

## Kunci serentak untuk entitas tanpa keunikan

Neo Feeder tidak memaksakan keunikan `(id_matkul, pertemuan)` pada Rencana Pembelajaran. Dua push
yang tumpang tindih sama-sama membaca rencana kosong dan sama-sama menyisipkan seluruh pertemuan,
menghasilkan duplikat. Kunci push per mata kuliah.

## Validasi prasyarat sebelum memanggil Feeder

"Program studi belum disinkronkan" jauh lebih berguna bagi operator daripada meneruskan
`error_code 15` yang tidak menyebut apa pun — sekaligus menghemat panggilan yang pasti gagal.

## Jangan panggil Feeder sungguhan dari pengujian otomatis

Lambat, rapuh, dan berisiko menulis data uji ke pelaporan resmi. Palsukan di tingkat HTTP
berdasarkan `act`, atau ganti kliennya. Untuk eksplorasi manual gunakan **sandbox**
(`sandbox2.php`), tidak pernah `live2.php`.
