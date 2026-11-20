# Panduan Pengambilan Screenshot Bukti Pengujian

Folder ini berisi **15 file placeholder** (file PNG kosong) dengan nama yang
sudah sesuai dengan referensi gambar di `README.md`. Tugas Anda: ganti setiap
file placeholder dengan screenshot asli hasil eksekusi cURL.

> Nama file **tidak boleh diubah**. Jika nama berubah, gambar tidak akan
> muncul di README.

---

## 1. Persiapan

### Terminal 1 — jalankan server

```powershell
cd D:\Project\pemrograman_web_itera_124140078\aditsaputra_124140078_pertemuan6
.\venv\Scripts\Activate.ps1
pserve development.ini --reload
```

Biarkan terminal ini tetap menyala. Jangan ditutup.

### Terminal 2 — untuk menjalankan cURL

```powershell
cd D:\Project\pemrograman_web_itera_124140078\aditsaputra_124140078_pertemuan6
.\venv\Scripts\Activate.ps1
```

### Reset data ke kondisi awal (opsional, agar ID rapi)

```powershell
$env:PGPASSWORD='pyramid_pass'
psql -h localhost -U pyramid_user -d pyramid_mahasiswa -c "TRUNCATE TABLE mahasiswa RESTART IDENTITY; TRUNCATE TABLE matakuliah RESTART IDENTITY;"
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

Kondisi awal yang diharapkan:

| Tabel | ID | Data |
| --- | --- | --- |
| mahasiswa | 1 | 12345 — Budi Santoso |
| mahasiswa | 2 | 54321 — Siti Aminah |
| matakuliah | 1 | IF25-22014 — Pengembangan Aplikasi Web |
| matakuliah | 2 | IF25-21012 — Basis Data |
| matakuliah | 3 | IF25-12003 — Algoritma dan Struktur Data |

---

## 2. Aturan Penulisan Perintah di PowerShell

| Aturan | Penjelasan |
| --- | --- |
| Selalu tulis `curl.exe` | `curl` di PowerShell adalah alias `Invoke-WebRequest`, bukan cURL asli. |
| POST/PUT wajib pakai `--%` | Menghentikan parsing PowerShell agar JSON tidak terpotong di spasi. |
| Setelah `--%`, pakai `%` tunggal | `%%` akan tercetak literal sebagai `%{http_code}`. |
| Body JSON pakai kutip ganda + `\"` | Contoh: `-d "{\"nim\":\"67890\"}"` |

---

## 3. Urutan Pengujian (WAJIB BERURUTAN)

Jalankan satu per satu. Ambil screenshot, simpan dengan nama yang tertulis,
lalu lanjut ke nomor berikutnya. Urutan penting karena beberapa langkah
saling bergantung (POST lalu DELETE pada ID yang sama).

### A. Endpoint Mahasiswa

#### 1. `01_mahasiswa_get_semua_mahasiswa.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa
```

Hasil yang diharapkan: `HTTP 200`, berisi 2 mahasiswa.

#### 2. `02_mahasiswa_get_detail_mahasiswa_id_1.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa/1
```

Hasil yang diharapkan: `HTTP 200`, detail Budi Santoso.

#### 3. `03_mahasiswa_post_tambah_mahasiswa.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nim\":\"67890\",\"nama\":\"Ahmad Fadli\",\"jurusan\":\"Teknik Elektro\",\"tanggal_lahir\":\"2001-11-05\",\"alamat\":\"Jl. Mawar No. 10, Surabaya\"}"
```

Hasil yang diharapkan: `HTTP 200`, `"success": true`, `"id": 3`.

#### 4. `04_mahasiswa_post_validasi_gagal_400_tanpa_nim.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nama\":\"Mahasiswa Tanpa NIM\",\"jurusan\":\"Informatika\"}"
```

Hasil yang diharapkan: `HTTP 400`, `{"error":"Field nim wajib diisi!"}`.

#### 5. `05_mahasiswa_put_update_mahasiswa_id_1.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X PUT http://localhost:6543/api/mahasiswa/1 -H "Content-Type: application/json" -d "{\"jurusan\":\"Informatika Medis\",\"alamat\":\"Jl. Dipati Ukur No. 88, Bandung\"}"
```

Hasil yang diharapkan: `HTTP 200`, jurusan berubah menjadi `Informatika Medis`.

#### 6. `06_mahasiswa_delete_hapus_mahasiswa_id_3.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X DELETE http://localhost:6543/api/mahasiswa/3
```

Hasil yang diharapkan: `HTTP 200`, pesan `"Mahasiswa dengan ID 3 berhasil dihapus"`.

#### 7. `07_mahasiswa_get_404_mahasiswa_tidak_ditemukan.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa/3
```

Hasil yang diharapkan: `HTTP 404`, `{"error":"Mahasiswa dengan ID 3 tidak ditemukan"}`.

---

### B. Endpoint Matakuliah

#### 8. `08_matakuliah_get_semua_matakuliah.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah
```

Hasil yang diharapkan: `HTTP 200`, berisi 3 mata kuliah.

#### 9. `09_matakuliah_get_detail_matakuliah_id_1.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah/1
```

Hasil yang diharapkan: `HTTP 200`, detail IF25-22014.

#### 10. `10_matakuliah_post_tambah_matakuliah.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22015\",\"nama_mk\":\"Kecerdasan Buatan\",\"sks\":3,\"semester\":7}"
```

Hasil yang diharapkan: `HTTP 200`, `"success": true`, `"id": 4`.

#### 11. `11_matakuliah_post_validasi_gagal_400_field_kurang.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22016\",\"nama_mk\":\"Jaringan Komputer\"}"
```

Hasil yang diharapkan: `HTTP 400`, `{"error":"Field sks wajib diisi!"}`.

#### 12. `12_matakuliah_post_validasi_gagal_400_sks_nol.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22017\",\"nama_mk\":\"Sistem Operasi\",\"sks\":0,\"semester\":3}"
```

Hasil yang diharapkan: `HTTP 400`, pesan bahwa `sks` harus bilangan bulat positif.

#### 13. `13_matakuliah_put_update_matakuliah_id_1.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X PUT http://localhost:6543/api/matakuliah/1 -H "Content-Type: application/json" -d "{\"nama_mk\":\"Pengembangan Aplikasi Web Lanjut\",\"sks\":4,\"semester\":5}"
```

Hasil yang diharapkan: `HTTP 200`, nama dan SKS berubah.

#### 14. `14_matakuliah_delete_hapus_matakuliah_id_4.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X DELETE http://localhost:6543/api/matakuliah/4
```

Hasil yang diharapkan: `HTTP 200`, pesan `"Matakuliah dengan ID 4 berhasil dihapus"`.

> Catatan: ID 4 adalah mata kuliah yang ditambahkan pada langkah 10.

#### 15. `15_matakuliah_get_404_matakuliah_tidak_ditemukan.png`

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah/4
```

Hasil yang diharapkan: `HTTP 404`, `{"error":"Matakuliah dengan ID 4 tidak ditemukan"}`.

---

## 4. Cara Mengambil Screenshot

1. Jalankan satu perintah di Terminal 2 sampai hasilnya muncul.
2. Tekan `Win` + `Shift` + `S`, lalu seret area terminal yang berisi
   **perintah dan hasilnya**.
3. Buka Paint / Word, tekan `Ctrl` + `V`.
4. Simpan sebagai PNG dengan nama file yang tertera pada langkah tersebut,
   ke folder `docs/screenshots/`.
5. Timpa file placeholder yang sudah ada.

Pastikan dalam satu gambar terlihat:

- Perintah cURL yang diketik.
- Response body JSON.
- Baris `HTTP 200` / `HTTP 400` / `HTTP 404`.

---

## 5. Verifikasi Akhir

Setelah semua 15 file terisi, cek ukuran file. File placeholder berukuran
0 byte, sedangkan screenshot asli berukuran puluhan hingga ratusan KB.

```powershell
Get-ChildItem docs\screenshots -Filter *.png |
    Select-Object Name, Length |
    Format-Table -AutoSize
```

Jika masih ada yang berukuran 0, berarti screenshot tersebut belum diisi.

Untuk memastikan README menampilkannya, buka `README.md` di VS Code lalu
gunakan **Markdown Preview** (`Ctrl` + `Shift` + `V`).

---

## 6. Catatan

- Screenshot versi lama telah dipindahkan ke `docs/screenshots_lama/` sebagai
  cadangan. Folder itu tidak direferensikan oleh README dan boleh dihapus
  setelah screenshot baru selesai dibuat.
- Jangan menyertakan password database pada screenshot.
