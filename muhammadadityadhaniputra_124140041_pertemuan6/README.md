# API Mahasiswa dan Matakuliah

## Identitas

- **Nama:** Muhammad Aditya Dhani Putra
- **NIM:** 124140041
- **Kelas Praktikum:** RA
- **Pertemuan:** 6 — Pyramid Framework

## Deskripsi

Aplikasi ini menyediakan REST API sederhana untuk mengelola data mahasiswa dan mata kuliah. Data disimpan di PostgreSQL menggunakan SQLAlchemy. Struktur database dibuat dengan migrasi Alembic.

## Instalasi

Pastikan Python dan PostgreSQL sudah terpasang. Buat dan aktifkan virtual environment dari folder ini:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
```

Buat database dan pengguna PostgreSQL. Jalankan perintah berikut dari `psql`:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
```

URL koneksi contoh ada di `development.ini` dan `production.ini`. Sesuaikan jika nama database, pengguna, atau kata sandi berbeda.

## Migrasi dan Menjalankan Aplikasi

Jalankan dari folder proyek setelah virtual environment aktif:

```powershell
alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`.

## Endpoint API

| Method | URL | Keterangan |
| --- | --- | --- |
| GET | `/api/mahasiswa` | Daftar mahasiswa |
| GET | `/api/mahasiswa/{id}` | Detail mahasiswa |
| POST | `/api/mahasiswa` | Tambah mahasiswa |
| PUT | `/api/mahasiswa/{id}` | Ubah mahasiswa |
| DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa |
| GET | `/api/matakuliah` | Daftar mata kuliah |
| GET | `/api/matakuliah/{id}` | Detail mata kuliah |
| POST | `/api/matakuliah` | Tambah mata kuliah |
| PUT | `/api/matakuliah/{id}` | Ubah mata kuliah |
| DELETE | `/api/matakuliah/{id}` | Hapus mata kuliah |

Contoh request dari terminal Windows:

```powershell
curl.exe http://localhost:6543/api/mahasiswa
curl.exe http://localhost:6543/api/matakuliah

'{"kode_mk":"IF3150","nama_mk":"Pemrograman Python","sks":3,"semester":5}' | Set-Content matakuliah.json -Encoding ascii
curl.exe -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" --data-binary "@matakuliah.json"
Remove-Item matakuliah.json
```

Field `sks` dan `semester` harus berupa bilangan bulat lebih dari nol. Jika field wajib tidak lengkap atau nilainya tidak valid, API mengembalikan status 400. ID yang tidak ditemukan mengembalikan status 404.

## Bukti Pengujian API

### Endpoint mahasiswa

![Pengujian endpoint mahasiswa](screenshot-mahasiswa.png)

### Endpoint mata kuliah

![Pengujian endpoint mata kuliah](screenshot-matakuliah.png)

## Struktur Folder

```
muhammadadityadhaniputra_124140041_pertemuan6/
├── development.ini
├── production.ini
├── setup.py
├── README.md
├── .gitignore
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    │       ├── 20261125_create_mahasiswa_table.py
    │       └── 20261125_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   └── initialize_db.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```
