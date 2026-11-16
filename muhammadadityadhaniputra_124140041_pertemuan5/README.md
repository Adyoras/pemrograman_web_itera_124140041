# Sistem Manajemen Perpustakaan

## Identitas

- **Nama:** Muhammad Aditya Dhani Putra
- **NIM:** 124140041
- **Kelas Praktikum:** RA
- **Pertemuan:** 5 — Python OOP

## Deskripsi

Program perpustakaan menyimpan buku dan majalah, menampilkan item yang tersedia, serta mencari item berdasarkan judul atau ID.

Konsep OOP yang digunakan:

- **Class dan object:** `Library`, `Book`, dan `Magazine` menjadi cetak biru untuk objek program.
- **Inheritance:** `Book` dan `Magazine` mewarisi atribut serta method dari `LibraryItem`.
- **Encapsulation:** koleksi di `Library` memakai atribut private `__koleksi`; status item dibaca melalui property `tersedia`.
- **Polymorphism:** setiap jenis item memiliki implementasi `get_detail()` yang berbeda.
- **Abstraction:** `LibraryItem` mewajibkan subclass mengisi method abstract `get_detail()`.

## Cara Menjalankan

Buka terminal di folder `tugas_perpustakaan`, lalu jalankan:

```bash
python main.py
```

Contoh latihan materi tersedia di folder `latihan`. Salah satu latihan dapat dijalankan dari folder utama dengan perintah:

```bash
python latihan/02_class_object.py
```

## Screenshot Hasil Program

![Hasil program sistem perpustakaan](tugas_perpustakaan/screenshot-library.png)

## Struktur Folder

```
muhammadadityadhaniputra_124140041_pertemuan5/
├── latihan/
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
├── tugas_perpustakaan/
│   ├── library_item.py
│   ├── member.py
│   ├── library.py
│   ├── main.py
│   └── screenshot-library.png
├── .gitignore
└── README.md
```
