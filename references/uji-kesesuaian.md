# Uji kesesuaian SIAKAD terhadap Neo Feeder

Daftar periksa untuk menilai SIAKAD yang sudah ada — atau menerima SIAKAD baru — terhadap
kebutuhan dan alur Neo Feeder. Tiap butir menunjuk sumbernya. Laporkan hasil sebagai tabel
**butir → bukti (file:baris / hasil uji) → lulus/gagal/tidak berlaku**; jangan menyatakan lulus
tanpa bukti.

## 0. Pemeriksaan otomatis dulu

```bash
python3 scripts/cek_aksi.py /path/ke/siakad        # nama act yang tidak ada → request menggantung
```

Setiap baris `TIDAK ADA` yang memang dipanggil ke Feeder adalah cacat pasti. Lalu, dengan
kredensial **sandbox**, `python3 scripts/feeder.py ping` dan `catalog` untuk memastikan versi
instalasi yang dihadapi.

## A. Cakupan data per tahap alur (panduan-pelaporan.md, Tab 1)

SIAKAD harus mampu menghasilkan — dan bila ia sumber datanya, mengirim — data tiap tahap, dalam
urutan ini:

| Tahap | Data yang wajib ada di SIAKAD | WS (nama benar) |
|---|---|---|
| 1 | Skala nilai per prodi; periode perkuliahan (tanggal mulai/selesai, daya tampung) | `GetListSkalaNilaiProdi`, `InsertSkalaNilaiProdi`, `GetListPeriodePerkuliahan`, `InsertPeriodePerkuliahan` |
| 2 | Penugasan dosen semester berjalan (**tarik**, bukan kirim); mata kuliah; kurikulum & pemetaan MK | `GetListPenugasanDosen`, `InsertMataKuliah`, `InsertKurikulum`, `InsertMatkulKurikulum` |
| 3 | Biodata (NIK 16 digit, nama ibu kandung) & riwayat pendidikan | `InsertBiodataMahasiswa`, `InsertRiwayatPendidikanMahasiswa` |
| 4 | Kelas, dosen pengajar, peserta kelas (KRS), aktivitas mahasiswa/MBKM | `InsertKelasKuliah`, `InsertDosenPengajarKelasKuliah`, `InsertPesertaKelasKuliah`, `InsertAktivitasMahasiswa` |
| 5 | Nilai akhir (angka/huruf/indeks), konversi MBKM, AKM (IPS/IPK/SKS) | `UpdateNilaiPerkuliahanKelas`, `InsertKonversiKampusMerdeka`, `InsertPerkuliahanMahasiswa`, `GetPerhitunganSKS` |
| 6 | Lulus/DO (SK yudisium, tanggal, nomor ijazah/PIN, IPK), transkrip | `InsertMahasiswaLulusDO`, `HitungTranskripAngkatan`, `GetTranskripMahasiswa` |

Gagal bila: modul tahap N bisa Push padahal induk tahap < N belum ber-ID Feeder, atau ada
tahap yang datanya tidak dimodelkan sama sekali.

## B. Aturan isian per menu (panduan-pelaporan.md, Tab 2 + aturan 3.1)

- [ ] NIK divalidasi 16 digit, tidak berulang > 8 angka sama (`196`); nama ibu kandung wajib.
- [ ] `nisn` dikirim (wajib walau kamus bilang opsional, `1144`).
- [ ] Telepon & email unik antarmahasiswa; tidak ada placeholder massal (aturan 3.1 §1.5).
- [ ] Kode mata kuliah unik per prodi.
- [ ] Nilai huruf diturunkan dari skala nilai prodi yang berlaku di semester itu; skala nilai
      harus ada sebelum nilai bisa diisi.
- [ ] Total bobot komponen/rencana evaluasi satu kelas = 100% bila evaluasi terstruktur
      (> 100 ditolak `1256`).
- [ ] Penugasan dosen semester berjalan sudah ada sebelum dosen dipasang di kelas; mengajar
      memakai `id_registrasi_dosen`.
- [ ] Setiap mahasiswa terikat satu kurikulum aktif prodinya.
- [ ] `tanggal_daftar` ≥ tanggal mulai semester masuk (3.1 §1.4); semua tanggal `yyyy-mm-dd`.
- [ ] Lulus: transkrip lengkap, total SKS memenuhi jenjang (contoh panduan: S1 minimal 144),
      minimal 1 AKM dan riwayat sudah tersinkron (`1306`).
- [ ] Aktivitas Kampus Merdeka mengacu pada program kementerian yang valid; aktivitas dan MK
      pengakuan ada sebelum konversi.
- [ ] Hitung AKM dijalankan **setelah** seluruh nilai semester masuk.
- [ ] Transkrip angkatan dihitung sebelum cetak transkrip akhir / pelaporan yudisium.

## C. Kesiapan checkpoint (panduan-pelaporan.md, Tab 4)

Uji dengan data satu semester penuh di sandbox:

- [ ] **Checkpoint 1** (≤ 2 bulan sejak awal kuliah) bisa dipenuhi: periode & daya tampung,
      biodata+riwayat mahasiswa baru, penugasan dosen, kelas+dosen+KRS **100%**, AKM awal.
- [ ] **Checkpoint 2**: semua nilai terisi (tidak ada K/T), AKM dihitung ulang, aktivitas &
      konversi, lulus/DO, lalu Validasi Feeder bersih.
- [ ] SIAKAD punya laporan pembanding terhadap `GetRekapLaporan` (mahasiswa baru, kelas, KRS,
      AKM, nilai per prodi & periode) — selisih = data belum terkirim.
- [ ] Monitoring masa studi bisa dicocokkan dengan `GetMonitoringAkademikSummary/List`
      (habis, kritis, waspada, belum AKM) bila instalasi 4.x.

## D. Perlakuan semester tutup & data terkunci (panduan-pelaporan.md, Tab 5)

- [ ] Push ke semester di luar periode aktif dicegah sebelum memanggil Feeder (cek `GetPeriode`
      / `GetPeriodeLampau`); bila tetap terkirim, `116` dicatat sebagai pesan yang jelas.
- [ ] UI SIAKAD **tidak** menawarkan perubahan NIM, data pokok (nama, NIK, TTL, ibu kandung),
      prodi/semester masuk, atau Lulus/DO yang sudah tersinkron lewat Feeder — mengarahkan ke
      PDDIKTI-Admin / alur Tipe 1→3.
- [ ] Skala nilai, MK, substansi, kurikulum, pemetaan MK boleh diubah kapan saja (tidak
      diblokir oleh kunci periode di SIAKAD).

## E. Integrasi web service (panduan-webservice.md, integrasi-siakad.md)

- [ ] Endpoint & kredensial dari konfigurasi, terpisah Live/Sandbox; pengembangan & uji di sandbox.
- [ ] Header `Content-Type: application/json`; timeout eksplisit di setiap panggilan.
- [ ] `error_code` dinormalisasi ke integer; hanya `0` sukses; `105` → token baru, ulangi sekali;
      `100`/`106`/`403` dilaporkan sebagai masalah akses, bukan data.
- [ ] Paginasi penuh `limit`/`offset`; satu halaman gagal = seluruh tarikan gagal.
- [ ] `filter` di-escape (kutip tunggal) — tidak ada interpolasi input pengguna mentah.
- [ ] Modul memiliki **Pull, Push, Check** terpisah; Check read-only, menyimpan selisih per field,
      menetapkan `synced`/`pending`/`failed` dari hasil perbandingan.
- [ ] Simpan `id_mahasiswa` **dan** `id_registrasi_mahasiswa`; ID Feeder tidak dijadikan PK lokal.
- [ ] `record` hanya berisi field yang dikenal aksi itu; `Update*` mengirim record lengkap.
- [ ] Read-back sebelum `synced`; duplikat (`630`) dipulihkan dengan mencari ID lewat natural key.
- [ ] Panggilan dijalankan lewat antrian dengan worker aktif; ada kunci untuk entitas tanpa
      keunikan (rencana pembelajaran per MK).
- [ ] Tidak memakai Generic CRUD (`InsertRecord`/`UpdateRecord`/`DeleteRecord`) untuk menulis.
- [ ] Hapus induk di Feeder tidak dilakukan selama anaknya masih dipakai (Feeder ikut menghapus
      anak secara senyap).
- [ ] Pengujian otomatis memalsukan Feeder di tingkat HTTP berdasarkan `act`; tidak ada test yang
      memanggil `live2.php`.

## F. Operasional

- [ ] IP egress server SIAKAD terdaftar & Aktif di whitelist (atau whitelist kosong secara sadar).
- [ ] Akun WS punya hak akses Web Service untuk database yang dipakai (Live/Sandbox).
- [ ] Setelah Push, operator menjalankan **Validasi Feeder** lalu **Sinkronisasi** di aplikasi;
      SIAKAD tidak menganggap data "terlapor" hanya karena sudah masuk Feeder lokal
      (`status_sync: belum sync`).
