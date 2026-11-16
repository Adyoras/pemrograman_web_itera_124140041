mahasiswa_prosedural = {
    "nama": "Budi Santoso",
    "nim": "124140201",
    "jurusan": "Teknik Informatika",
    "ipk": 3.45,
}


def cetak_profil(data_mahasiswa):
    """Menampilkan profil dari data mahasiswa."""
    print(
        f"{data_mahasiswa['nama']} ({data_mahasiswa['nim']}) - "
        f"{data_mahasiswa['jurusan']} | IPK: {data_mahasiswa['ipk']:.2f}"
    )


def ubah_ipk(data_mahasiswa, ipk_baru):
    """Mengubah IPK jika nilainya berada di antara 0 dan 4."""
    if 0 <= ipk_baru <= 4:
        data_mahasiswa["ipk"] = ipk_baru


print("PENDEKATAN PROSEDURAL")
cetak_profil(mahasiswa_prosedural)
ubah_ipk(mahasiswa_prosedural, 3.75)
cetak_profil(mahasiswa_prosedural)


class Mahasiswa:
    """Menyimpan data dan perilaku seorang mahasiswa."""

    def __init__(self, nama, nim, jurusan, ipk):
        """Mengisi profil mahasiswa saat objek dibuat."""
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def cetak_profil(self):
        """Menampilkan profil mahasiswa ini."""
        print(
            f"{self.nama} ({self.nim}) - {self.jurusan} | IPK: {self.ipk:.2f}"
        )

    def ubah_ipk(self, ipk_baru):
        """Mengubah IPK jika nilainya berada di antara 0 dan 4."""
        if 0 <= ipk_baru <= 4:
            self.ipk = ipk_baru


print("\nPENDEKATAN OOP")
mahasiswa_oop = Mahasiswa(
    "Siti Rahma", "124140202", "Teknik Informatika", 3.80
)
mahasiswa_oop.cetak_profil()
mahasiswa_oop.ubah_ipk(3.92)
mahasiswa_oop.cetak_profil()
