# Pertemuan 6 — RESTful API Manajemen Mahasiswa & Matakuliah (Pyramid + PostgreSQL)

## Identitas Praktikan

| Keterangan | Data |
| --- | --- |
| **Nama Lengkap** | Adit Saputra |
| **NIM** | 124140078 |
| **Kelas Praktikum** | RA |
| **Mata Kuliah** | Pengembangan Aplikasi Web |
| **Program Studi** | Teknik Informatika — ITERA |
| **Pertemuan** | 6 (Pyramid Framework) |

---

## Deskripsi Aplikasi

Aplikasi ini adalah **RESTful API** berbasis framework **Pyramid** yang berfungsi
mengelola dua entitas data: **Mahasiswa** dan **Matakuliah**. Aplikasi
mengimplementasikan seluruh prinsip arsitektur yang dipelajari pada Pertemuan 6:

- **Model data ORM** dengan SQLAlchemy (`pyramid_mahasiswa/models/`).
- **Migrasi skema database** dengan Alembic (`pyramid_mahasiswa/alembic/`).
- **Routing URL Dispatch** dengan predikat `request_method` (`routes.py`).
- **View controller CRUD** dengan renderer JSON (`views/`).
- **Database PostgreSQL** sebagai penyimpanan data.
- **Transaction management otomatis** melalui `pyramid_tm` + `zope.sqlalchemy`.

Respons API menggunakan format JSON dengan status code yang tepat:
`200 OK` untuk operasi sukses, `400 Bad Request` untuk validasi gagal,
dan `404 Not Found` untuk data yang tidak ditemukan.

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
| `kode_mk` | Text | Unique, Not Null (contoh: `IF2110`) |
| `nama_mk` | Text | Not Null (contoh: `Pemrograman Web`) |
| `sks` | Integer | Not Null, divalidasi > 0 |
| `semester` | Integer | Not Null, divalidasi > 0 |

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
├── test_api.py                     # skrip uji seluruh endpoint (cURL-like)
├── scripts_buat_screenshot.py      # generator bukti screenshot README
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

## Prasyarat

- **Python 3.10+** (diuji pada Python 3.12.10)
- **PostgreSQL 14+** (diuji pada PostgreSQL 18) yang sedang berjalan
- **Git**, terminal/PowerShell, dan **cURL** / Postman untuk pengujian

---

## Langkah Instalasi

### 1. Clone repositori

```bash
git clone https://github.com/<username>/pemrograman_web_itera_124140078.git
cd pemrograman_web_itera_124140078/aditsaputra_124140078_pertemuan6
```

### 2. Buat & aktifkan virtual environment

```bash
# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

> Jika PowerShell menolak eksekusi skrip, jalankan sekali:
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`

### 3. Pasang dependensi

```bash
pip install --upgrade pip setuptools wheel
pip install -e ".[testing]"
```

### 4. Siapkan database PostgreSQL

Masuk ke psql sebagai superuser:

```bash
psql -U postgres
```

Jalankan perintah SQL berikut:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;

-- PostgreSQL 15 ke atas
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
\q
```

Connection string sudah terpasang di `development.ini` dan `production.ini`:

```ini
sqlalchemy.url = postgresql://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

> Sesuaikan user/password/host bila konfigurasi PostgreSQL Anda berbeda.

---

## Migrasi Database (Alembic)

Jalankan dari root folder proyek (sejajar dengan `development.ini`).

### Terapkan seluruh migrasi

```bash
alembic -c development.ini upgrade head
```

Migrasi yang akan dijalankan:

1. `20261112_create_mahasiswa_table.py` — membuat tabel `mahasiswa`
2. `20261112_create_matakuliah_table.py` — membuat tabel `matakuliah`

### Perintah migrasi lain yang berguna

```bash
alembic -c development.ini current          # revisi aktif
alembic -c development.ini history          # riwayat migrasi
alembic -c development.ini downgrade -1     # batalkan 1 revisi
alembic -c development.ini upgrade +1       # maju 1 revisi
```

### Membuat migrasi baru (autogenerate)

```bash
alembic -c development.ini revision --autogenerate -m "create matakuliah table"
```

---

## Seeding Data Awal

Setelah migrasi berhasil, masukkan data awal (2 mahasiswa + 4 mata kuliah):

```bash
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

Verifikasi data langsung dari PostgreSQL:

```bash
psql -h localhost -U pyramid_user -d pyramid_mahasiswa -c "SELECT * FROM matakuliah;"
```

---

## Menjalankan Server

```bash
pserve development.ini --reload
```

Server berjalan di **http://localhost:6543**.

Hentikan dengan `Ctrl+C`. Untuk mode produksi gunakan:

```bash
pserve production.ini
```

---

## Pengujian API dengan cURL

### 1. READ ALL — seluruh mahasiswa

```bash
curl -X GET http://localhost:6543/api/mahasiswa
```

### 2. READ ONE — detail mahasiswa

```bash
curl -X GET http://localhost:6543/api/mahasiswa/1
```

### 3. CREATE — tambah mahasiswa

```bash
curl -X POST http://localhost:6543/api/mahasiswa \
  -H "Content-Type: application/json" \
  -d '{"nim":"67890","nama":"Ahmad Fadli","jurusan":"Teknik Elektro","tanggal_lahir":"2001-11-05","alamat":"Jl. Mawar No. 10, Surabaya"}'
```

### 4. UPDATE — ubah mahasiswa

```bash
curl -X PUT http://localhost:6543/api/mahasiswa/1 \
  -H "Content-Type: application/json" \
  -d '{"jurusan":"Informatika Medis","alamat":"Jl. Dipati Ukur No. 88, Bandung"}'
```

### 5. DELETE — hapus mahasiswa

```bash
curl -X DELETE http://localhost:6543/api/mahasiswa/3
```

### 6. READ ALL — seluruh mata kuliah

```bash
curl -X GET http://localhost:6543/api/matakuliah
```

### 7. READ ONE — detail mata kuliah

```bash
curl -X GET http://localhost:6543/api/matakuliah/1
```

### 8. CREATE — tambah mata kuliah

```bash
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF4010","nama_mk":"Kecerdasan Buatan","sks":3,"semester":7}'
```

### 9. UPDATE — ubah mata kuliah

```bash
curl -X PUT http://localhost:6543/api/matakuliah/1 \
  -H "Content-Type: application/json" \
  -d '{"nama_mk":"Pemrograman Web Lanjut","sks":4,"semester":4}'
```

### 10. DELETE — hapus mata kuliah

```bash
curl -X DELETE http://localhost:6543/api/matakuliah/4
```

### Pengujian validasi (400) dan not found (404)

```bash
# 400 - field wajib tidak lengkap
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF4020","nama_mk":"Jaringan Komputer"}'

# 400 - sks tidak boleh nol
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF4030","nama_mk":"Sistem Operasi","sks":0,"semester":3}'

# 404 - data tidak ditemukan
curl -X GET http://localhost:6543/api/matakuliah/999
```

### Menjalankan seluruh skenario sekaligus

```bash
python test_api.py
```

Skrip ini mencetak perintah cURL, status code, dan body respons
untuk seluruh 16 skenario pengujian.

### Menjalankan unit test

```bash
pytest tests/test_api.py -v
```

Hasil: **16 passed** (menggunakan SQLite in-memory, tidak menyentuh database asli).

---

## Bukti Tangkapan Layar Pengujian

Seluruh screenshot dihasilkan dari eksekusi nyata terhadap server
`pserve development.ini` dengan database PostgreSQL.

### A. Endpoint Mahasiswa

| No | Pengujian | Hasil | Screenshot |
| --- | --- | --- | --- |
| 1 | `GET /api/mahasiswa` — semua data | 200 OK | ![GET semua mahasiswa](docs/screenshots/01_mahasiswa_get_semua_mahasiswa.png) |
| 2 | `GET /api/mahasiswa/1` — detail | 200 OK | ![GET detail mahasiswa](docs/screenshots/02_mahasiswa_get_detail_mahasiswa_id_1.png) |
| 3 | `POST /api/mahasiswa` — tambah data | 200 OK | ![POST mahasiswa](docs/screenshots/03_mahasiswa_post_tambah_mahasiswa.png) |
| 4 | `POST /api/mahasiswa` — tanpa `nim` | 400 Bad Request | ![Validasi 400 mahasiswa](docs/screenshots/04_mahasiswa_post_validasi_gagal_400_tanpa_nim.png) |
| 5 | `PUT /api/mahasiswa/1` — update | 200 OK | ![PUT mahasiswa](docs/screenshots/05_mahasiswa_put_update_mahasiswa_id_1.png) |
| 6 | `DELETE /api/mahasiswa/3` — hapus | 200 OK | ![DELETE mahasiswa](docs/screenshots/06_mahasiswa_delete_hapus_mahasiswa_id_3.png) |
| 7 | `GET /api/mahasiswa/3` — sudah dihapus | 404 Not Found | ![404 mahasiswa](docs/screenshots/07_mahasiswa_get_404_mahasiswa_tidak_ditemukan.png) |

### B. Endpoint Matakuliah

| No | Pengujian | Hasil | Screenshot |
| --- | --- | --- | --- |
| 8 | `GET /api/matakuliah` — semua data | 200 OK | ![GET semua matakuliah](docs/screenshots/08_matakuliah_get_semua_matakuliah.png) |
| 9 | `GET /api/matakuliah/1` — detail | 200 OK | ![GET detail matakuliah](docs/screenshots/09_matakuliah_get_detail_matakuliah_id_1.png) |
| 10 | `POST /api/matakuliah` — tambah data | 200 OK | ![POST matakuliah](docs/screenshots/10_matakuliah_post_tambah_matakuliah.png) |
| 11 | `POST /api/matakuliah` — field kurang | 400 Bad Request | ![Validasi 400 field kurang](docs/screenshots/11_matakuliah_post_validasi_gagal_400_field_kurang.png) |
| 12 | `POST /api/matakuliah` — `sks` = 0 | 400 Bad Request | ![Validasi 400 sks nol](docs/screenshots/12_matakuliah_post_validasi_gagal_400_sks_nol.png) |
| 13 | `PUT /api/matakuliah/1` — update | 200 OK | ![PUT matakuliah](docs/screenshots/13_matakuliah_put_update_matakuliah_id_1.png) |
| 14 | `DELETE /api/matakuliah/4` — hapus | 200 OK | ![DELETE matakuliah](docs/screenshots/14_matakuliah_delete_hapus_matakuliah_id_4.png) |
| 15 | `GET /api/matakuliah/4` — sudah dihapus | 404 Not Found | ![404 matakuliah](docs/screenshots/15_matakuliah_get_404_matakuliah_tidak_ditemukan.png) |

### C. Bukti Migrasi & Seeding Database

```text
$ alembic -c development.ini upgrade head
INFO  [alembic.runtime.migration] Running upgrade  -> 64e24eab7179, create mahasiswa table
INFO  [alembic.runtime.migration] Running upgrade 64e24eab7179 -> 208a78ad043e, create matakuliah table

$ alembic -c development.ini current
208a78ad043e (head)

$ python -m pyramid_mahasiswa.scripts.initialize_db development.ini
Berhasil memasukkan data seeding awal (mahasiswa & matakuliah)!

$ psql -U pyramid_user -d pyramid_mahasiswa -c "SELECT * FROM matakuliah;"
 id | kode_mk |         nama_mk          | sks | semester
----+---------+--------------------------+-----+----------
  1 | IF2110  | Pemrograman Web          |   3 |        3
  2 | IF3140  | Basis Data               |   4 |        5
  3 | IF2230  | Struktur Data            |   3 |        4
  4 | IF3150  | Rekayasa Perangkat Lunak |   3 |        5
(4 rows)
```

---

## Catatan Teknis

- **Validasi `sks` & `semester`**: kedua kolom bertipe `Integer` dan divalidasi
  harus bilangan bulat **positif (> 0)**. Nilai `0`, negatif, atau non-angka
  dikembalikan sebagai `400 Bad Request`.
- **`kode_mk` unik**: pelanggaran constraint `UNIQUE` ditangkap sebagai
  `400 Bad Request` dengan pesan yang informatif.
- **Konversi ID URL**: parameter `{id}` dari URL berupa string, sehingga
  dikonversi ke `integer` sebelum query agar kompatibel dengan PostgreSQL
  (menghindari error `operator does not exist: integer = character varying`).
- **`dbsession.flush()`**: dipanggil setelah `add()` agar nilai `id` hasil
  autoincrement langsung tersedia pada respons JSON.
- **PEP 8**: kode ditulis dengan panjang baris maksimal 79 karakter,
  docstring pada setiap fungsi, dan penamaan `snake_case`.

---

## .gitignore

Direktori `venv/`, file database lokal (`*.sqlite`), serta cache Python
(`__pycache__/`, `*.pyc`) sudah terdaftar pada `.gitignore` sehingga tidak
ikut terunggah ke GitHub.
