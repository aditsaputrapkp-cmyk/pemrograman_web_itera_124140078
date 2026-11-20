# Pertemuan 6 — RESTful API Manajemen Mahasiswa & Matakuliah

Aplikasi RESTful API berbasis **Pyramid Framework**, **SQLAlchemy ORM**, **Alembic**,
dan **PostgreSQL** untuk mengelola data **Mahasiswa** dan **Matakuliah**.

---

## 1. Identitas Praktikan

| Keterangan | Data |
| --- | --- |
| **Nama Lengkap** | Adit Saputra |
| **NIM** | 124140078 |
| **Kelas Praktikum** | RA |
| **Mata Kuliah** | Pengembangan Aplikasi Web (PAW) |
| **Program Studi** | Teknik Informatika — ITERA |
| **Pertemuan** | 6 (Pyramid Framework) |
| **Nama Tugas** | Manajemen Matakuliah |

---

## 2. Deskripsi Aplikasi

Aplikasi ini merupakan **RESTful API** yang dibangun dengan **Pyramid Framework**
dan menyimpan data pada database **PostgreSQL**. Terdapat dua entitas data yang
dikelola, yaitu **Mahasiswa** dan **Matakuliah**, masing-masing dengan lima
operasi CRUD (Create, Read, Update, Delete) melalui endpoint HTTP.

Aplikasi mengimplementasikan arsitektur yang dipelajari pada Pertemuan 6:

- **Model data ORM** dengan SQLAlchemy (`pyramid_mahasiswa/models/`).
- **Migrasi skema database** dengan Alembic (`pyramid_mahasiswa/alembic/`).
- **Routing URL Dispatch** dengan predikat `request_method` (`routes.py`).
- **View controller CRUD** dengan renderer JSON (`views/`).
- **Database PostgreSQL** sebagai penyimpanan data permanen.
- **Transaction management otomatis** melalui `pyramid_tm` + `zope.sqlalchemy`,
  sehingga transaksi di-commit saat respons sukses dan di-rollback saat error.

Respons API selalu berformat **JSON** dengan status code yang tepat:

| Status Code | Makna |
| --- | --- |
| `200 OK` | Operasi berhasil |
| `400 Bad Request` | Data yang dikirim tidak lengkap / tidak valid |
| `404 Not Found` | Data dengan ID yang diminta tidak ditemukan |

### Daftar Endpoint

| No | Method | Endpoint | Deskripsi |
| --- | --- | --- | --- |
| 1 | `GET` | `/api/mahasiswa` | Menampilkan seluruh daftar mahasiswa |
| 2 | `GET` | `/api/mahasiswa/{id}` | Detail mahasiswa berdasarkan ID (404 jika tidak ada) |
| 3 | `POST` | `/api/mahasiswa` | Menambahkan mahasiswa baru (400 jika field wajib kosong) |
| 4 | `PUT` | `/api/mahasiswa/{id}` | Memperbarui data mahasiswa |
| 5 | `DELETE` | `/api/mahasiswa/{id}` | Menghapus data mahasiswa |
| 6 | `GET` | `/api/matakuliah` | Menampilkan seluruh daftar mata kuliah |
| 7 | `GET` | `/api/matakuliah/{id}` | Detail mata kuliah berdasarkan ID (404 jika tidak ada) |
| 8 | `POST` | `/api/matakuliah` | Menambahkan mata kuliah baru (400 jika field wajib kosong) |
| 9 | `PUT` | `/api/matakuliah/{id}` | Memperbarui data mata kuliah |
| 10 | `DELETE` | `/api/matakuliah/{id}` | Menghapus data mata kuliah |

### Skema Tabel `matakuliah`

| Kolom | Tipe | Atribut |
| --- | --- | --- |
| `id` | Integer | Primary Key, Autoincrement |
| `kode_mk` | Text | Unique, Not Null (contoh: `IF25-22014`) |
| `nama_mk` | Text | Not Null (contoh: `Pengembangan Aplikasi Web`) |
| `sks` | Integer | Not Null, divalidasi harus > 0 |
| `semester` | Integer | Not Null, divalidasi harus > 0 |

### Data Awal (Seeding)

| Tabel | ID | Data |
| --- | --- | --- |
| `mahasiswa` | 1 | NIM `12345` — Budi Santoso — Teknik Informatika |
| `mahasiswa` | 2 | NIM `54321` — Siti Aminah — Sistem Informasi |
| `matakuliah` | 1 | `IF25-22014` — Pengembangan Aplikasi Web — 3 SKS — Semester 5 |
| `matakuliah` | 2 | `IF25-21012` — Basis Data — 3 SKS — Semester 3 |
| `matakuliah` | 3 | `IF25-12003` — Algoritma dan Struktur Data — 4 SKS — Semester 3 |

### Struktur Direktori

```text
aditsaputra_124140078_pertemuan6/
├── development.ini
├── production.ini
├── testing.ini
├── setup.py
├── alembic.ini
├── README.md
├── .gitignore
├── test_api.py                     # skrip uji seluruh endpoint
├── scripts_buat_screenshot.py      # generator bukti screenshot
├── docs/
│   └── screenshots/                # 15 tangkapan layar bukti pengujian
├── tests/
│   └── test_api.py                 # unit test pytest (16 test)
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── pshell.py
    ├── alembic/
    │   ├── env.py
    │   ├── script.py.mako
    │   └── versions/
    │       ├── 20261112_create_mahasiswa_table.py
    │       └── 20261112_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```

---

## 3. Prasyarat

- **Python 3.10+** (diuji pada Python 3.12.10)
- **PostgreSQL 14+** (diuji pada PostgreSQL 18) yang sedang berjalan
- **Git**, terminal/PowerShell, dan **cURL** atau Postman untuk pengujian

---

## 4. Langkah Instalasi Lingkungan

### 4.1 Clone repositori

```bash
git clone https://github.com/<username>/pemrograman_web_itera_124140078.git
cd pemrograman_web_itera_124140078/aditsaputra_124140078_pertemuan6
```

### 4.2 Buat & aktifkan virtual environment

```powershell
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

> Jika PowerShell menolak eksekusi skrip, jalankan sekali:
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`

Pastikan prompt terminal menampilkan awalan `(venv)`.

### 4.3 Pasang dependensi

```powershell
pip install --upgrade pip setuptools wheel
pip install -e ".[testing]"
```

Verifikasi paket utama sudah terpasang:

```powershell
pip list
```

Pastikan `pyramid`, `SQLAlchemy`, `alembic`, `waitress`, dan `psycopg2-binary`
tercantum dalam daftar.

### 4.4 Siapkan database PostgreSQL

Masuk ke psql sebagai superuser:

```powershell
psql -U postgres
```

Jalankan perintah SQL berikut:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;

-- Khusus PostgreSQL 15 ke atas
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
\q
```

> Jika database dan user tersebut **sudah ada**, lewati langkah ini.
> Jangan membuat ulang database yang sudah berisi data.

Connection string terpasang pada `development.ini` dan `production.ini`:

```ini
sqlalchemy.url = postgresql://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

> Sesuaikan username, password, dan host bila konfigurasi PostgreSQL Anda
> berbeda. **Jangan menuliskan password asli pada README atau repositori publik.**

---

## 5. Migrasi Database (Alembic)

Jalankan seluruh perintah dari **root folder proyek** (sejajar dengan
`development.ini`) dan pastikan virtual environment aktif.

### 5.1 Terapkan seluruh migrasi

```powershell
alembic -c development.ini upgrade head
```

Migrasi yang dijalankan berurutan:

1. `20261112_create_mahasiswa_table.py` — membuat tabel `mahasiswa`
2. `20261112_create_matakuliah_table.py` — membuat tabel `matakuliah`

### 5.2 Periksa status migrasi

```powershell
alembic -c development.ini current
alembic -c development.ini history
```

Revisi terakhir yang diharapkan: `208a78ad043e (head)`.

### 5.3 Perintah migrasi lain yang berguna

```powershell
alembic -c development.ini downgrade -1     # batalkan 1 revisi
alembic -c development.ini upgrade +1       # maju 1 revisi
```

### 5.4 Membuat migrasi baru (autogenerate)

```powershell
alembic -c development.ini revision --autogenerate -m "create matakuliah table"
```

> Pastikan model sudah terdaftar di `pyramid_mahasiswa/models/__init__.py`
> sebelum menjalankan autogenerate, agar tabel terdeteksi.

---

## 6. Seeding Data Awal

Setelah migrasi berhasil, masukkan data awal (2 mahasiswa + 3 mata kuliah):

```powershell
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

Output yang diharapkan:

```text
Berhasil memasukkan data seeding awal (mahasiswa & matakuliah)!
```

Skrip seeding bersifat **idempotent** — aman dijalankan berulang kali tanpa
menimbulkan duplikasi data maupun `IntegrityError`.

Verifikasi data langsung dari PostgreSQL:

```powershell
$env:PGPASSWORD='pyramid_pass'
psql -h localhost -U pyramid_user -d pyramid_mahasiswa -c "SELECT * FROM matakuliah;"
psql -h localhost -U pyramid_user -d pyramid_mahasiswa -c "SELECT id, nim, nama FROM mahasiswa;"
```

Hasil yang diharapkan pada tabel `matakuliah`:

```text
 id |  kode_mk   |           nama_mk           | sks | semester
----+------------+-----------------------------+-----+----------
  1 | IF25-22014 | Pengembangan Aplikasi Web   |   3 |        5
  2 | IF25-21012 | Basis Data                  |   3 |        3
  3 | IF25-12003 | Algoritma dan Struktur Data |   4 |        3
(3 rows)
```

---

## 7. Menjalankan Server

Dari root folder proyek dengan virtual environment aktif:

```powershell
pserve development.ini --reload
```

Output yang diharapkan:

```text
Starting server in PID 12345.
INFO  [waitress:449][MainThread] Serving on http://127.0.0.1:6543
```

Server berjalan di **http://localhost:6543**.
Hentikan dengan `Ctrl+C`. Untuk mode produksi:

```powershell
pserve production.ini
```

---

## 8. Pengujian API dengan cURL

### 8.1 Catatan penting untuk pengguna Windows PowerShell

| Aturan | Penjelasan |
| --- | --- |
| Gunakan `curl.exe` | Di PowerShell, `curl` adalah alias `Invoke-WebRequest` yang **tidak** mendukung opsi `-X`, `-d`, dan `-H` seperti cURL asli. |
| Gunakan `--%` untuk POST/PUT | Menghentikan parsing PowerShell agar isi JSON tidak terpotong pada karakter spasi. |
| Gunakan `%` tunggal setelah `--%` | Penulisan `%%` akan tercetak literal sebagai `%{http_code}`. |
| Body JSON memakai kutip ganda + `\"` | Contoh: `-d "{\"nim\":\"67890\"}"`. |

Buka **terminal kedua** (biarkan terminal `pserve` tetap menyala), aktifkan
virtual environment, lalu jalankan perintah berikut satu per satu.

### 8.2 Mahasiswa

```powershell
# 1. READ ALL
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa

# 2. READ ONE
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa/1

# 3. CREATE
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nim\":\"67890\",\"nama\":\"Ahmad Fadli\",\"jurusan\":\"Teknik Elektro\",\"tanggal_lahir\":\"2001-11-05\",\"alamat\":\"Jl. Mawar No. 10, Surabaya\"}"

# 4. VALIDASI 400 (tanpa nim)
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nama\":\"Mahasiswa Tanpa NIM\",\"jurusan\":\"Informatika\"}"

# 5. UPDATE
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X PUT http://localhost:6543/api/mahasiswa/1 -H "Content-Type: application/json" -d "{\"jurusan\":\"Informatika Medis\",\"alamat\":\"Jl. Dipati Ukur No. 88, Bandung\"}"

# 6. DELETE
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X DELETE http://localhost:6543/api/mahasiswa/3

# 7. NOT FOUND 404
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa/3
```

### 8.3 Matakuliah

```powershell
# 8. READ ALL
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah

# 9. READ ONE
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah/1

# 10. CREATE
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22015\",\"nama_mk\":\"Kecerdasan Buatan\",\"sks\":3,\"semester\":7}"

# 11. VALIDASI 400 (field kurang)
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22016\",\"nama_mk\":\"Jaringan Komputer\"}"

# 12. VALIDASI 400 (sks = 0)
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22017\",\"nama_mk\":\"Sistem Operasi\",\"sks\":0,\"semester\":3}"

# 13. UPDATE
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X PUT http://localhost:6543/api/matakuliah/1 -H "Content-Type: application/json" -d "{\"nama_mk\":\"Pengembangan Aplikasi Web Lanjut\",\"sks\":4,\"semester\":5}"

# 14. DELETE
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X DELETE http://localhost:6543/api/matakuliah/4

# 15. NOT FOUND 404
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah/4
```

### 8.4 Alternatif sintaks Bash / macOS / Linux

```bash
curl -X GET http://localhost:6543/api/matakuliah

curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF25-22015","nama_mk":"Kecerdasan Buatan","sks":3,"semester":7}'
```

### 8.5 Menjalankan seluruh skenario sekaligus

```powershell
python test_api.py
```

Skrip ini mencetak perintah cURL, status code, dan body respons untuk seluruh
skenario pengujian.

### 8.6 Menjalankan unit test

```powershell
pytest tests/test_api.py -v
```

Hasil: **16 passed** (menggunakan SQLite in-memory, tidak menyentuh database asli).

---

## 9. Bukti Tangkapan Layar Pengujian

Seluruh screenshot berikut dihasilkan dari eksekusi **nyata** terhadap server
`pserve development.ini` dengan database **PostgreSQL**, menggunakan perintah
cURL pada Windows PowerShell.

### A. Endpoint Mahasiswa

#### 1. `GET /api/mahasiswa` — Menampilkan seluruh mahasiswa

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa
```

Hasil: **HTTP 200**, menampilkan 2 data mahasiswa.

![GET semua mahasiswa](docs/screenshots/01_mahasiswa_get_semua_mahasiswa.png)

#### 2. `GET /api/mahasiswa/1` — Detail mahasiswa

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa/1
```

Hasil: **HTTP 200**, detail mahasiswa ID 1.

![GET detail mahasiswa](docs/screenshots/02_mahasiswa_get_detail_mahasiswa_id_1.png)

#### 3. `POST /api/mahasiswa` — Menambahkan mahasiswa

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nim\":\"67890\",\"nama\":\"Ahmad Fadli\",\"jurusan\":\"Teknik Elektro\",\"tanggal_lahir\":\"2001-11-05\",\"alamat\":\"Jl. Mawar No. 10, Surabaya\"}"
```

Hasil: **HTTP 200**, `"success": true`, data baru memperoleh `"id": 3`.

![POST mahasiswa](docs/screenshots/03_mahasiswa_post_tambah_mahasiswa.png)

#### 4. `POST /api/mahasiswa` — Validasi gagal (tanpa `nim`)

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/mahasiswa -H "Content-Type: application/json" -d "{\"nama\":\"Mahasiswa Tanpa NIM\",\"jurusan\":\"Informatika\"}"
```

Hasil: **HTTP 400**, `{"error":"Field nim wajib diisi!"}`.

![Validasi 400 mahasiswa](docs/screenshots/04_mahasiswa_post_validasi_gagal_400_tanpa_nim.png)

#### 5. `PUT /api/mahasiswa/1` — Memperbarui mahasiswa

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X PUT http://localhost:6543/api/mahasiswa/1 -H "Content-Type: application/json" -d "{\"jurusan\":\"Informatika Medis\",\"alamat\":\"Jl. Dipati Ukur No. 88, Bandung\"}"
```

Hasil: **HTTP 200**, `jurusan` berubah menjadi `Informatika Medis`.

![PUT mahasiswa](docs/screenshots/05_mahasiswa_put_update_mahasiswa_id_1.png)

#### 6. `DELETE /api/mahasiswa/3` — Menghapus mahasiswa

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X DELETE http://localhost:6543/api/mahasiswa/3
```

Hasil: **HTTP 200**, `"Mahasiswa dengan ID 3 berhasil dihapus"`.

![DELETE mahasiswa](docs/screenshots/06_mahasiswa_delete_hapus_mahasiswa_id_3.png)

#### 7. `GET /api/mahasiswa/3` — Data tidak ditemukan

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/mahasiswa/3
```

Hasil: **HTTP 404**, `{"error":"Mahasiswa dengan ID 3 tidak ditemukan"}`.

![404 mahasiswa](docs/screenshots/07_mahasiswa_get_404_mahasiswa_tidak_ditemukan.png)

### B. Endpoint Matakuliah

#### 8. `GET /api/matakuliah` — Menampilkan seluruh mata kuliah

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah
```

Hasil: **HTTP 200**, menampilkan 3 data mata kuliah.

![GET semua matakuliah](docs/screenshots/08_matakuliah_get_semua_matakuliah.png)

#### 9. `GET /api/matakuliah/1` — Detail mata kuliah

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah/1
```

Hasil: **HTTP 200**, detail `IF25-22014`.

![GET detail matakuliah](docs/screenshots/09_matakuliah_get_detail_matakuliah_id_1.png)

#### 10. `POST /api/matakuliah` — Menambahkan mata kuliah

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22015\",\"nama_mk\":\"Kecerdasan Buatan\",\"sks\":3,\"semester\":7}"
```

Hasil: **HTTP 200**, `"success": true`, data baru memperoleh `"id": 4`.

![POST matakuliah](docs/screenshots/10_matakuliah_post_tambah_matakuliah.png)

#### 11. `POST /api/matakuliah` — Validasi gagal (field kurang)

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22016\",\"nama_mk\":\"Jaringan Komputer\"}"
```

Hasil: **HTTP 400**, `{"error":"Field sks wajib diisi!"}`.

![Validasi 400 field kurang](docs/screenshots/11_matakuliah_post_validasi_gagal_400_field_kurang.png)

#### 12. `POST /api/matakuliah` — Validasi gagal (`sks` = 0)

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF25-22017\",\"nama_mk\":\"Sistem Operasi\",\"sks\":0,\"semester\":3}"
```

Hasil: **HTTP 400**,
`{"error":"Field sks harus berupa bilangan bulat positif (> 0)"}`.

![Validasi 400 sks nol](docs/screenshots/12_matakuliah_post_validasi_gagal_400_sks_nol.png)

#### 13. `PUT /api/matakuliah/1` — Memperbarui mata kuliah

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X PUT http://localhost:6543/api/matakuliah/1 -H "Content-Type: application/json" -d "{\"nama_mk\":\"Pengembangan Aplikasi Web Lanjut\",\"sks\":4,\"semester\":5}"
```

Hasil: **HTTP 200**, `nama_mk` dan `sks` berhasil diperbarui.

![PUT matakuliah](docs/screenshots/13_matakuliah_put_update_matakuliah_id_1.png)

#### 14. `DELETE /api/matakuliah/4` — Menghapus mata kuliah

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" -X DELETE http://localhost:6543/api/matakuliah/4
```

Hasil: **HTTP 200**, `"Matakuliah dengan ID 4 berhasil dihapus"`.

![DELETE matakuliah](docs/screenshots/14_matakuliah_delete_hapus_matakuliah_id_4.png)

#### 15. `GET /api/matakuliah/4` — Data tidak ditemukan

```powershell
curl.exe --% -s -w "\nHTTP %{http_code}\n" http://localhost:6543/api/matakuliah/4
```

Hasil: **HTTP 404**, `{"error":"Matakuliah dengan ID 4 tidak ditemukan"}`.

![404 matakuliah](docs/screenshots/15_matakuliah_get_404_matakuliah_tidak_ditemukan.png)

### C. Ringkasan Hasil Pengujian

| No | Pengujian | Endpoint | Status | Keterangan |
| --- | --- | --- | --- | --- |
| 1 | GET semua mahasiswa | `/api/mahasiswa` | **200** | Berhasil |
| 2 | GET detail mahasiswa | `/api/mahasiswa/1` | **200** | Berhasil |
| 3 | POST mahasiswa | `/api/mahasiswa` | **200** | Berhasil, ID 3 |
| 4 | POST tanpa `nim` | `/api/mahasiswa` | **400** | Validasi berjalan |
| 5 | PUT mahasiswa | `/api/mahasiswa/1` | **200** | Berhasil |
| 6 | DELETE mahasiswa | `/api/mahasiswa/3` | **200** | Berhasil |
| 7 | GET data terhapus | `/api/mahasiswa/3` | **404** | Not found berjalan |
| 8 | GET semua matakuliah | `/api/matakuliah` | **200** | Berhasil |
| 9 | GET detail matakuliah | `/api/matakuliah/1` | **200** | Berhasil |
| 10 | POST matakuliah | `/api/matakuliah` | **200** | Berhasil, ID 4 |
| 11 | POST field kurang | `/api/matakuliah` | **400** | Validasi berjalan |
| 12 | POST `sks` = 0 | `/api/matakuliah` | **400** | Validasi berjalan |
| 13 | PUT matakuliah | `/api/matakuliah/1` | **200** | Berhasil |
| 14 | DELETE matakuliah | `/api/matakuliah/4` | **200** | Berhasil |
| 15 | GET data terhapus | `/api/matakuliah/4` | **404** | Not found berjalan |

### D. Bukti Migrasi & Seeding Database

```text
$ alembic -c development.ini upgrade head
INFO  [alembic.runtime.migration] Running upgrade  -> 64e24eab7179, create mahasiswa table
INFO  [alembic.runtime.migration] Running upgrade 64e24eab7179 -> 208a78ad043e, create matakuliah table

$ alembic -c development.ini current
208a78ad043e (head)

$ python -m pyramid_mahasiswa.scripts.initialize_db development.ini
Berhasil memasukkan data seeding awal (mahasiswa & matakuliah)!
```

---

## 10. Catatan Teknis

- **Validasi `sks` & `semester`**: kedua kolom bertipe `Integer` dan divalidasi
  harus bilangan bulat **positif (> 0)**. Nilai `0`, negatif, atau non-angka
  dikembalikan sebagai `400 Bad Request`.
- **`kode_mk` unik**: pelanggaran constraint `UNIQUE` ditangkap sebagai
  `400 Bad Request` dengan pesan yang informatif, bukan `500`.
- **`nim` unik**: sama seperti `kode_mk`, pelanggaran constraint `UNIQUE` pada
  `nim` (baik saat `POST` maupun `PUT`) ditangkap sebagai `400 Bad Request`.
- **Konversi ID URL**: parameter `{id}` dari URL berupa string, sehingga
  dikonversi ke `integer` sebelum query agar kompatibel dengan PostgreSQL
  (menghindari error `operator does not exist: integer = character varying`).
- **`dbsession.flush()`**: dipanggil setelah `add()` agar nilai `id` hasil
  autoincrement langsung tersedia pada respons JSON.
- **Seeding idempotent**: `setup_models()` hanya menyisipkan data yang belum
  ada (dicek lewat `nim` dan `kode_mk`), sehingga skrip aman dijalankan
  berulang kali tanpa `IntegrityError` maupun duplikasi baris.
- **PEP 8**: kode ditulis dengan panjang baris maksimal 79 karakter,
  docstring pada setiap fungsi, dan penamaan `snake_case`.

---

## 11. Berkas yang Tidak Diunggah ke GitHub (`.gitignore`)

Direktori virtual environment, file database lokal, dan cache Python **wajib**
dikecualikan dari repositori. Berkas `.gitignore` pada proyek ini sudah memuat:

| Kategori | Pola | Keterangan |
| --- | --- | --- |
| Virtual environment | `venv/`, `env/`, `.venv/`, `ENV/` | Tidak diunggah |
| Cache Python | `__pycache__/`, `*.py[cod]`, `*.so` | Tidak diunggah |
| Database lokal | `*.sqlite`, `*.sqlite3`, `*.db` | Tidak diunggah |
| Hasil build | `*.egg-info/`, `dist/`, `build/`, `eggs/`, `.eggs/` | Tidak diunggah |
| Pengujian | `.pytest_cache/`, `.coverage`, `htmlcov/` | Tidak diunggah |
| Editor / OS | `.vscode/`, `.idea/`, `*.swp`, `.DS_Store`, `Thumbs.db` | Tidak diunggah |
| Log & sementara | `*.log`, `.hypothesis/` | Tidak diunggah |

Untuk memastikan tidak ada berkas terlarang yang ikut ter-track Git:

```powershell
git ls-files | Select-String "venv/|__pycache__|\.pyc$|\.sqlite"
```

Jika perintah tersebut tidak menghasilkan output, berarti tidak ada berkas
terlarang yang terunggah.

> Data sensitif seperti password database **tidak** dituliskan pada README.
> Sesuaikan nilai pada `development.ini` secara lokal.

---

## 12. Ringkasan Perintah Cepat

```powershell
# 1. Aktifkan virtual environment
.\venv\Scripts\Activate.ps1

# 2. Terapkan migrasi
alembic -c development.ini upgrade head

# 3. Seeding data awal
python -m pyramid_mahasiswa.scripts.initialize_db development.ini

# 4. Jalankan server
pserve development.ini --reload

# 5. Jalankan unit test (terminal terpisah)
pytest tests/test_api.py -v
```
