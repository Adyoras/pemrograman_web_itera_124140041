# Rak Cerita — Manajemen Buku Pribadi

## Identitas

- **Nama Lengkap:** Muhammad Aditya Dhani Putra
- **NIM:** 124140041
- **Kelas Praktikum:** RA
- **Pertemuan:** 3 — React Basics

## Deskripsi

Rak Cerita dipakai untuk mencatat buku yang sudah dimiliki, sedang dibaca, atau ingin dibeli. Daftar bisa dicari berdasarkan judul atau penulis, dan datanya tetap tersimpan di browser.

## Fitur

- Menambah, mengedit, dan menghapus buku
- Menandai status buku: dimiliki, sedang dibaca, atau ingin dibeli
- Mencari buku dari judul dan nama penulis
- Memfilter daftar berdasarkan status
- Melihat jumlah buku pada tiap status di halaman Statistik
- Menyimpan koleksi ke `localStorage`
- Validasi judul dan penulis dengan pesan langsung pada form

## Instalasi dan Menjalankan

Pastikan Node.js versi 20 atau lebih baru sudah terpasang.

```bash
npm install
npm run dev
```

Buka alamat lokal yang ditampilkan Vite. Untuk menjalankan unit test dan build produksi:

```bash
npm test
npm run build
```

## Teknologi React

- **Functional components:** `BookForm`, `BookFilter`, `BookList`, `BookCard`, halaman Koleksi, dan halaman Statistik.
- **Hooks:** `useState` mengelola form dan filter; `useEffect` mengatur judul halaman dan menyimpan data.
- **Context API:** `BookProvider` membagikan data serta aksi buku ke seluruh halaman.
- **Custom hooks:** `useLocalStorage` membaca/menyimpan koleksi; `useBookStats` menghitung jumlah buku per status.
- **React Router:** navigasi antara halaman Koleksi (`/`) dan Statistik (`/stats`).
- **PropTypes:** memeriksa props pada komponen.
- **Unit test:** React Testing Library dan Vitest menguji form, filter, daftar, Context, hooks, dan navigasi.

## Tangkapan Layar

### Halaman koleksi

![Halaman koleksi Rak Cerita](screenshot-home.png)

### Hasil unit test di terminal

![Hasil unit test npm test di terminal](screenshot-test.png)

## Struktur Folder

```
muhammadadityadhaniputra_124140041_pertemuan3/
├── index.html
├── package.json
├── vite.config.js
├── src/
│   ├── components/
│   ├── context/
│   ├── hooks/
│   ├── pages/
│   ├── test/
│   └── tests/
├── screenshot-home.png
├── screenshot-test.png
└── README.md
```
