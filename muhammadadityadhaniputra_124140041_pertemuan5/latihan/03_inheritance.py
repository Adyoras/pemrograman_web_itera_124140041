class Kendaraan:
    """Menyimpan informasi dasar kendaraan."""

    def __init__(self, merek, model):
        """Mengisi merek dan model kendaraan."""
        self.merek = merek
        self.model = model

    def deskripsi(self):
        """Mengembalikan nama kendaraan."""
        return f"{self.merek} {self.model}"

    def klakson(self):
        """Mengembalikan suara klakson kendaraan."""
        return "Tin tin!"


class Mobil(Kendaraan):
    """Kendaraan dengan informasi jumlah pintu."""

    def __init__(self, merek, model, jumlah_pintu):
        """Mengisi data mobil dan memanggil constructor induk."""
        super().__init__(merek, model)
        self.jumlah_pintu = jumlah_pintu

    def deskripsi(self):
        """Mengembalikan deskripsi mobil beserta jumlah pintunya."""
        return f"{super().deskripsi()} dengan {self.jumlah_pintu} pintu"

    def klakson(self):
        """Mengembalikan suara klakson mobil."""
        return "Telolet!"


class Motor(Kendaraan):
    """Kendaraan roda dua."""

    def klakson(self):
        """Mengembalikan suara klakson motor."""
        return "Bip bip!"


mobil = Mobil("Toyota", "Avanza", 5)
motor = Motor("Honda", "Vario")

print(mobil.deskripsi())
print("Klakson:", mobil.klakson())
print(motor.deskripsi())
print("Klakson:", motor.klakson())
