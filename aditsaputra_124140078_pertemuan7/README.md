# CatalogAPI - REST API Katalog Produk (Pyramid + SQLAlchemy + Alembic)

Tugas Praktikum Pertemuan 7 - Basis Data: SQLAlchemy, Alembic & Pyramid.

## Identitas Praktikan

| | |
|---|---|
| **Nama Lengkap** | Adit Saputra |
| **NIM** | 124140078 |
| **Kelas Praktikum** | RA |
| **Mata Kuliah** | Pemrograman Aplikasi Web |
| **Pertemuan** | 7 - Basis Data: SQLAlchemy, Alembic & Pyramid |

## Deskripsi Aplikasi

CatalogAPI adalah backend REST API untuk pengelolaan **kategori** dan **produk**.
Aplikasi dibangun berlapis (layered architecture) agar tanggung jawab tiap
komponen terpisah:

| Layer | Lokasi | Tanggung Jawab |
|---|---|---|
| Models | `catalog_api/models/` | Definisi tabel & relasi SQLAlchemy ORM |
| Schemas | `catalog_api/schemas/` | Validasi input & serialisasi output (Marshmallow) |
| Services | `catalog_api/services/` | Logika bisnis (cek duplikat, soft delete, filter) |
| Views | `catalog_api/views/` | Handler HTTP, status code, dan respons JSON |
| Migration | `catalog_api/alembic/` | Evolusi skema database (Alembic) |

## Relasi 2 Model

Aplikasi memiliki dua model yang berelasi **one-to-many**:

```
Category (1) ──────< (N) Product
```

### `Category` - tabel `categories`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id` | Integer | Primary key, auto increment |
| `name` | String(80) | **Unik**, terindeks, wajib |
| `description` | Text | Nullable, maks. 500 karakter |
| `is_active` | Boolean | Default `true`, dipakai untuk soft delete |
| `created_at` | DateTime | Otomatis (UTC) |
| `updated_at` | DateTime | Otomatis saat update (UTC) |

### `Product` - tabel `products`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id` | Integer | Primary key, auto increment |
| `name` | String(100) | Terindeks, wajib |
| `description` | Text | Nullable, maks. 500 karakter |
| `price` | Float | Wajib, minimal `0.01` |
| `sku` | String(50) | **Unik**, wajib, 5-50 karakter |
| `stock` | Float | Default `0`, minimal `0` |
| `is_active` | Boolean | Default `true`, dipakai untuk soft delete |
| `category_id` | Integer | **Foreign key** → `categories.id`, `ON DELETE CASCADE` |
| `created_at` | DateTime | Otomatis (UTC) |
| `updated_at` | DateTime | Otomatis saat update (UTC) |

### Implementasi relationship (SQLAlchemy)

```python
# models/category.py
products = relationship(
    'Product',
    back_populates='category',
    cascade='all, delete-orphan',
    lazy='select',
)

# models/product.py
category_id = Column(
    ForeignKey('categories.id', ondelete='CASCADE'),
    nullable=False,
    index=True,
)
category = relationship('Category', back_populates='products')
```

Manfaat relasi ini pada API: respons produk menyertakan objek `category`
bernested (`{"id": 1, "name": "Elektronik"}`), dan daftar produk dapat difilter
berdasarkan kategori lewat query string `?category_id=`.

## Daftar Endpoint

### Categories

| Method | Endpoint | Fungsi | Status Sukses |
|---|---|---|---|
| GET | `/api/v1/categories` | Daftar kategori aktif | 200 |
| POST | `/api/v1/categories` | Buat kategori baru | 201 |
| GET | `/api/v1/categories/{id}` | Detail kategori | 200 |
| PUT | `/api/v1/categories/{id}` | Update parsial | 200 |
| DELETE | `/api/v1/categories/{id}` | Soft delete | 204 |

### Products

| Method | Endpoint | Fungsi | Status Sukses |
|---|---|---|---|
| GET | `/api/v1/products` | Daftar produk aktif (opsional `?category_id=`) | 200 |
| POST | `/api/v1/products` | Buat produk (validasi SKU unik & kategori ada) | 201 |
| GET | `/api/v1/products/{id}` | Detail produk | 200 |
| PUT | `/api/v1/products/{id}` | Update parsial (`sku` & `category_id` immutable) | 200 |
| DELETE | `/api/v1/products/{id}` | Soft delete | 204 |

### Status error yang dipakai

| Status | Kondisi |
|---|---|
| `400 Bad Request` | Payload JSON tidak valid, atau gagal validasi Marshmallow, atau `category_id` tidak ditemukan |
| `404 Not Found` | Resource tidak ada / sudah soft delete |
| `409 Conflict` | SKU produk atau nama kategori sudah dipakai |

## Struktur Folder

```
aditsaputra_124140078_pertemuan7/
├── .env                     # kredensial (TIDAK di-commit)
├── .gitignore
├── development.ini
├── production.ini
├── testing.ini
├── pyproject.toml
├── README.md
├── catalog_api/
│   ├── __init__.py          # entry point + CORS + JSON renderer
│   ├── routes.py
│   ├── alembic/
│   │   ├── env.py
│   │   └── versions/
│   ├── models/
│   │   ├── __init__.py      # get_database_url, session factory, request.dbsession
│   │   ├── meta.py          # naming convention + Base
│   │   ├── base.py          # BaseModel (id, created_at, updated_at)
│   │   ├── category.py
│   │   └── product.py
│   ├── schemas/
│   │   ├── category.py
│   │   └── product.py
│   ├── services/
│   │   ├── category.py
│   │   └── product.py
│   ├── scripts/
│   │   └── initialize_db.py # seeding idempoten
│   └── views/
│       ├── __init__.py
│       ├── category.py
│       ├── product.py
│       ├── cors.py
│       ├── default.py
│       └── notfound.py
├── tests/
│   ├── conftest.py
│   └── test_api.py          # 9 unit test
├── kripto/                  # dokumentasi screenshot (15 gambar)
│   ├── 01-products-list.png
│   ├── 02-product-detail.png
│   ├── 03-product-create.png
│   ├── 04-product-edit.png
│   ├── 05-categories-list.png
│   ├── 06-category-detail.png
│   ├── 07-category-create.png
│   ├── 08-api-products-json.png
│   ├── 09-api-categories-json.png
│   ├── 10-api-product-detail-json.png
│   ├── 11-terminal-pytest.png
│   ├── 12-terminal-alembic.png
│   ├── 13-terminal-psql-tables.png
│   ├── 14-terminal-psql-data.png
│   └── 15-struktur-folder.png
└── frontend/                # BONUS: React + Vite + Tailwind
    ├── index.html
    ├── package.json
    ├── vite.config.js
    └── src/
        ├── api/
        │   └── productApi.js
        ├── components/
        │   ├── product/
        │   │   ├── ProductItem.jsx
        │   │   └── ProductList.jsx
        │   └── category/
        │       └── CategoryList.jsx
        ├── pages/
        │   ├── ProductListPage.jsx
        │   ├── ProductDetailPage.jsx
        │   ├── ProductFormPage.jsx
        │   ├── CategoryListPage.jsx
        │   ├── CategoryDetailPage.jsx
        │   └── CategoryFormPage.jsx
        ├── App.jsx
        ├── index.css
        └── main.jsx
```

## Prasyarat

- Python 3.10-3.13
- PostgreSQL 12+ (proyek ini diuji pada PostgreSQL 18)
- Git

## Langkah Instalasi

### 1. Clone & masuk folder

```bash
git clone <URL_REPO> pemrograman_web_itera_124140078
cd pemrograman_web_itera_124140078/aditsaputra_124140078_pertemuan7
```

### 2. Buat & aktifkan virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instal dependensi

```bash
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

### 4. Buat database PostgreSQL

```bash
psql -U postgres -h localhost -c "CREATE DATABASE catalog_api_db;"
```

## Konfigurasi `.env`

Buat file `.env` di root proyek (sejajar `development.ini`):

```ini
# Konfigurasi Database
DB_USER=postgres
DB_PASSWORD=password_postgres_anda
DB_HOST=localhost
DB_PORT=5432
DB_NAME=catalog_api_db

# Konfigurasi Aplikasi
APP_SECRET=supersecretkey
DEBUG=true
```

> `.env` **tidak boleh** di-commit. File ini sudah masuk `.gitignore`.

Catatan teknis: URL database dibangun dengan `URL.create()` di
`catalog_api/models/__init__.py` menggunakan drivername **`postgresql+psycopg2`**
agar sesuai dengan paket `psycopg2-binary` (SQLAlchemy 2.1 tidak lagi otomatis
memilih psycopg2 untuk drivername `postgresql`). Cara ini juga aman untuk
password yang mengandung karakter khusus seperti `@`, `#`, atau `/`.

## Perintah Migrasi Alembic

Jalankan dari root proyek (folder yang berisi `development.ini`):

```bash
# 1. Terapkan semua migrasi
alembic -c development.ini upgrade head

# 2. Cek versi migrasi saat ini
alembic -c development.ini current

# 3. Buat migrasi baru setelah mengubah model
alembic -c development.ini revision --autogenerate -m "Deskripsi perubahan"

# 4. Rollback satu langkah
alembic -c development.ini downgrade -1
```

### Seeding data awal

```bash
python -m catalog_api.scripts.initialize_db
```

Script ini **idempoten** - aman dijalankan berulang kali. Data yang dibuat:
2 kategori (`Elektronik`, `Aksesoris`) dan 3 produk (`LP1001`, `SP2002`, `MW3003`).

## Menjalankan Server

```bash
pserve development.ini
```

Server berjalan di `http://localhost:6543`. Cek cepat:

```bash
curl http://localhost:6543/api/v1/products
```

### Contoh penggunaan

**Buat kategori:**
```bash
curl -X POST http://localhost:6543/api/v1/categories \
  -H "Content-Type: application/json" \
  -d '{"name": "Furnitur", "description": "Perabot rumah"}'
```

**Buat produk:**
```bash
curl -X POST http://localhost:6543/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Kursi Kantor", "description": "Ergonomis", "price": 450000, "sku": "KR001", "stock": 12, "category_id": 3}'
```

**Filter produk per kategori:**
```bash
curl "http://localhost:6543/api/v1/products?category_id=1"
```

**Update parsial:**
```bash
curl -X PUT http://localhost:6543/api/v1/products/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop Premium v2", "price": 1499.99}'
```

**Soft delete:**
```bash
curl -X DELETE http://localhost:6543/api/v1/products/1
```

> PowerShell: gunakan `curl.exe` (bukan alias `curl`) dan kirim body lewat file
> dengan `--data-binary "@payload.json"` agar quoting JSON tidak bermasalah.

## Menjalankan Unit Test

```bash
pytest tests -q
```

Hasil yang diharapkan:

```
.........                                                                [100%]
9 passed
```

Test memakai `testing.ini` (SQLite `testing.sqlite`), **terpisah** dari database
PostgreSQL development. Daftar test:

| Test | Cakupan |
|---|---|
| `test_category_model` | Model Category: id, created_at, is_active |
| `test_product_model` | Model Product + relasi ke Category |
| `test_create_category_endpoint` | POST kategori → 201 |
| `test_list_categories_endpoint` | GET daftar kategori → 200 |
| `test_create_product_endpoint` | POST produk + nested category → 201 |
| `test_create_product_invalid_category` | FK kategori tidak ada → 400 |
| `test_create_product_duplicate_sku` | SKU duplikat → 409 |
| `test_update_product_endpoint` | PUT parsial → 200, `sku` tetap |
| `test_delete_product_endpoint` | DELETE soft delete → 204 lalu 404 |

## Menjalankan Frontend React (Bonus)

Frontend berada di folder `frontend/`, dibangun dengan **React 19 + Vite 8 +
Tailwind CSS v4** (JSX murni, tanpa TypeScript).

### 1. Instal dependensi

```bash
cd frontend
npm install
```

### 2. Pastikan backend aktif lebih dulu

Di terminal terpisah, dari root proyek:

```bash
pserve development.ini
```

Backend harus hidup di `http://localhost:6543` karena frontend memanggil
`http://localhost:6543/api/v1`.

### 3. Jalankan dev server

```bash
npm run dev
```

Buka `http://localhost:5173`.

### 4. Build produksi (opsional)

```bash
npm run build      # output ke frontend/dist
npm run preview    # pratinjau hasil build
```

### Fitur antarmuka

| Halaman | Route | Fungsi |
|---|---|---|
| Product List | `/products` | Tabel produk + filter kategori + tombol hapus |
| Product Detail | `/products/:id` | Detail produk + Edit/Delete/Back |
| Product Form | `/products/new`, `/products/:id/edit` | Form create/edit dengan validasi klien + server |
| Category List | `/categories` | Tabel kategori + tombol hapus |
| Category Detail | `/categories/:id` | Detail kategori + daftar produk di dalamnya |
| Category Form | `/categories/new`, `/categories/:id/edit` | Form create/edit kategori |

### Catatan integrasi penting

1. **`category_id` wajib saat membuat produk.** Form menyediakan dropdown
   kategori yang diambil dari `GET /api/v1/categories`. Jika daftar kategori
   kosong, buat kategori terlebih dahulu lewat menu **Categories**.
2. **`sku` dan `category_id` tidak bisa diubah saat edit.** Ini mengikuti
   `ProductUpdateSchema` di backend; form menyembunyikan kedua field tersebut
   pada mode edit.
3. **CORS sudah ditangani backend.** Header CORS dipasang lewat subscriber
   `NewResponse` di `catalog_api/__init__.py` dan route `OPTIONS` di
   `views/cors.py`, sehingga request dari `localhost:5173` ke `localhost:6543`
   diizinkan. Sudah diverifikasi dengan preflight `OPTIONS` → `200 OK`.
4. **Error validasi server ditampilkan per-field.** `productApi.js`
   mengekstrak `errors` dari respons Marshmallow, lalu `ProductFormPage`
   memetakannya ke field yang bersangkutan.

## Dokumentasi Screenshot

Seluruh bukti pengujian tersimpan di folder [`kripto/`](kripto). Ada 15 gambar
yang dikelompokkan menjadi empat bagian: antarmuka frontend, respons REST API,
hasil pengujian, dan struktur folder.

### A. Antarmuka Frontend React

**1. Daftar Produk** - tabel produk dengan filter kategori, badge status, dan
tombol aksi. Data diambil langsung dari `GET /api/v1/products`.

![Daftar produk](kripto/01-products-list.png)

**2. Detail Produk** - menampilkan SKU, kategori (hasil relasi), harga, stok,
deskripsi, dan tombol Edit/Delete/Back.

![Detail produk](kripto/02-product-detail.png)

**3. Form Tambah Produk** - dropdown kategori diambil dari
`GET /api/v1/categories`, dengan validasi sisi klien.

![Form tambah produk](kripto/03-product-create.png)

**4. Form Edit Produk** - SKU dan kategori disembunyikan karena immutable
sesuai `ProductUpdateSchema`.

![Form edit produk](kripto/04-product-edit.png)

**5. Daftar Kategori** - CRUD kategori lengkap.

![Daftar kategori](kripto/05-categories-list.png)

**6. Detail Kategori** - menampilkan daftar produk yang berelasi dengan
kategori tersebut (bukti relasi one-to-many).

![Detail kategori](kripto/06-category-detail.png)

**7. Form Tambah Kategori**

![Form tambah kategori](kripto/07-category-create.png)

### B. Respons REST API (JSON)

**8. `GET /api/v1/products`** - daftar produk beserta objek `category` hasil
relasi.

![API daftar produk](kripto/08-api-products-json.png)

**9. `GET /api/v1/categories`**

![API daftar kategori](kripto/09-api-categories-json.png)

**10. `GET /api/v1/products/1`** - detail satu produk.

![API detail produk](kripto/10-api-product-detail-json.png)

### C. Hasil Pengujian & Migrasi

**11. `pytest tests -v`** - 9 test lulus.

![Hasil pytest](kripto/11-terminal-pytest.png)

**12. Status migrasi Alembic** - `current` dan `history` menunjukkan revisi
`887520f56877 (head)` sudah diterapkan.

![Status migrasi Alembic](kripto/12-terminal-alembic.png)

**13. Tabel hasil migrasi** - `categories`, `products`, dan
`alembic_version` terbuat di PostgreSQL.

![Tabel PostgreSQL](kripto/13-terminal-psql-tables.png)

**14. Isi tabel produk** - data hasil seeding dengan kolom kategori hasil JOIN.

![Data produk](kripto/14-terminal-psql-data.png)

### D. Struktur Folder

**15. Struktur proyek** - backend Pyramid, frontend React, folder `tests/`,
dan folder `kripto/` (tanpa `venv/`, `node_modules/`, `__pycache__/`).

![Struktur folder](kripto/15-struktur-folder.png)

## Catatan Implementasi

1. **Soft delete** - `DELETE` tidak menghapus baris, hanya mengubah
   `is_active = false`. Data riwayat tetap terjaga dan produk/kategori tidak
   muncul lagi di endpoint GET.
2. **Validasi berlapis** - Marshmallow memvalidasi tipe/panjang/rentang, service
   layer memvalidasi aturan bisnis (SKU unik, nama kategori unik), dan view
   memvalidasi keberadaan foreign key.
3. **Field read-only** - `id`, `created_at`, `updated_at` memakai
   `dump_only=True` sehingga tidak bisa diubah klien.
4. **`sku` & `category_id` immutable saat update** - `ProductUpdateSchema` tidak
   memuat kedua field tersebut agar identitas produk dan relasinya stabil.
5. **Isolasi testing** - `__init__.py` dan `alembic/env.py` mendeteksi
   `testing.ini` / `testing.sqlite` / `dbengine` dan **tidak** menimpa URL-nya
   dengan PostgreSQL dari `.env`, sehingga `pytest` tidak menyentuh database
   development.
6. **CORS** - header CORS ditambahkan pada setiap respons lewat subscriber
   `NewResponse`, ditambah view khusus untuk preflight `OPTIONS`.

## File yang Tidak Di-commit

Sudah terdaftar di `.gitignore`:

```
venv/
.env
__pycache__/
node_modules/
*.sqlite
```

Folder `frontend/` juga memiliki `.gitignore` sendiri yang mengabaikan
`node_modules/` dan `dist/`.
