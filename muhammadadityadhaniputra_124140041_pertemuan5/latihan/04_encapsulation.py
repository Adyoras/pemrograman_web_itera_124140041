class RekeningBank:
    """Menyimpan saldo rekening dengan akses melalui property."""

    def __init__(self, nama_pemilik, saldo_awal):
        """Membuat rekening dengan saldo awal yang tidak negatif."""
        self.nama_pemilik = nama_pemilik
        self.__saldo = max(0, saldo_awal)

    @property
    def saldo(self):
        """Mengembalikan saldo rekening."""
        return self.__saldo

    @saldo.setter
    def saldo(self, jumlah):
        """Mengubah saldo jika jumlahnya tidak negatif."""
        if jumlah < 0:
            raise ValueError("Saldo tidak boleh negatif.")
        self.__saldo = jumlah

    def setor(self, jumlah):
        """Menambahkan uang ke saldo jika jumlahnya positif."""
        if jumlah > 0:
            self.__saldo += jumlah
            print(f"Setor berhasil. Saldo sekarang: Rp {self.saldo:,.0f}")
        else:
            print("Jumlah setoran harus lebih dari nol.")


rekening = RekeningBank("Aditya", 500000)
print(f"Saldo awal: Rp {rekening.saldo:,.0f}")
rekening.setor(150000)

try:
    rekening.saldo = -100000
except ValueError as error:
    print("Peringatan:", error)

print(f"Saldo akhir: Rp {rekening.saldo:,.0f}")
