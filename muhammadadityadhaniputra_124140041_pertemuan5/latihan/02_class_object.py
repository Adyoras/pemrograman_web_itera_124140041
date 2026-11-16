class Mahasiswa:
    """Menyimpan data mahasiswa dan mata kuliah yang diambil."""

    universitas = "Institut Teknologi Sumatera"
    jumlah_mahasiswa = 0

    def __init__(self, nama, nim, ipk):
        """Mengisi data mahasiswa baru."""
        self.nama = nama
        self.nim = nim
        self.ipk = ipk
        self.mata_kuliah = []
        Mahasiswa.jumlah_mahasiswa += 1

    def tambah_mata_kuliah(self, nama_mata_kuliah):
        """Menambahkan mata kuliah ke daftar mahasiswa."""
        self.mata_kuliah.append(nama_mata_kuliah)

    def __str__(self):
        """Mengembalikan profil mahasiswa untuk ditampilkan."""
        return f"{self.nama} ({self.nim}) - IPK {self.ipk:.2f}"

    def __repr__(self):
        """Mengembalikan ringkasan objek mahasiswa."""
        return f"Mahasiswa('{self.nama}', '{self.nim}', {self.ipk})"


mahasiswa_1 = Mahasiswa("Aditya", "124140041", 3.70)
mahasiswa_2 = Mahasiswa("Siti", "124140202", 3.45)
mahasiswa_1.tambah_mata_kuliah("Pemrograman Web")
mahasiswa_1.tambah_mata_kuliah("Basis Data")

print("Universitas:", Mahasiswa.universitas)
print("Jumlah mahasiswa:", Mahasiswa.jumlah_mahasiswa)
print("Profil:", mahasiswa_1)
print("Mata kuliah:", mahasiswa_1.mata_kuliah)
print("Representasi objek:", repr(mahasiswa_2))
