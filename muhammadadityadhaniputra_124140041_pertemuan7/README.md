# API Kategori dan Produk

## Identitas

- **Nama:** Muhammad Aditya Dhani Putra
- **NIM:** 124140041
- **Kelas Praktikum:** RA
- **Pertemuan:** 7 — SQLAlchemy, Alembic, dan Pyramid

## Deskripsi

Aplikasi ini adalah REST API sederhana untuk mengelola kategori dan produk. Satu kategori bisa memiliki banyak produk. Data produk menyimpan `kategori_id` sebagai foreign key ke tabel kategori.

Validasi data menggunakan Marshmallow. Query database dipisah ke service kategori dan produk, sedangkan perubahan tabel diatur lewat Alembic.

## Instalasi

Pastikan Python dan PostgreSQL sudah terpasang. Buat database dari `psql`:

```sql
CREATE DATABASE toko_db;
```

Buat virtual environment dari folder ini, lalu pasang aplikasi:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[testing]"
```

Salin `.env.example` menjadi `.env`. Sesuaikan `DATABASE_URL` dengan username, password, host, dan nama database PostgreSQL milik Anda. File `.env` tidak diunggah ke Git.

## Migrasi dan Menjalankan Server

Jalankan perintah berikut dari folder proyek:

```powershell
alembic -c development.ini upgrade head
pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`.

## Endpoint

| Method | URL | Keterangan |
| --- | --- | --- |
| GET | `/api/v1/kategori` | Melihat semua kategori |
| POST | `/api/v1/kategori` | Menambah kategori |
| GET | `/api/v1/kategori/{id}` | Melihat detail kategori |
| PUT | `/api/v1/kategori/{id}` | Mengubah kategori |
| DELETE | `/api/v1/kategori/{id}` | Menghapus kategori beserta produknya |
| GET | `/api/v1/produk` | Melihat semua produk |
| POST | `/api/v1/produk` | Menambah produk |
| GET | `/api/v1/produk/{id}` | Melihat detail produk |
| PUT | `/api/v1/produk/{id}` | Mengubah produk |
| DELETE | `/api/v1/produk/{id}` | Menghapus produk |

Contoh menambahkan kategori dan produk lewat PowerShell:

```powershell
curl.exe -X POST http://localhost:6543/api/v1/kategori -H "Content-Type: application/json" -d '{"nama":"Elektronik","deskripsi":"Barang elektronik"}'
curl.exe -X POST http://localhost:6543/api/v1/produk -H "Content-Type: application/json" -d '{"nama":"Keyboard","harga":150000,"stok":5,"kategori_id":1}'
```

Field wajib yang tidak lengkap atau nilainya tidak sesuai akan mendapat status `400`. Data yang tidak ditemukan akan mendapat status `404`.

## Pengujian

Jalankan semua unit test dengan:

```powershell
pytest
```

Test memakai SQLite sementara, jadi tidak mengubah data di PostgreSQL.
