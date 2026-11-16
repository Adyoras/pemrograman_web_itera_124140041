from abc import ABC, abstractmethod


class Bentuk(ABC):
    """Dasar bentuk yang harus memiliki perhitungan luas."""

    @abstractmethod
    def hitung_luas(self):
        """Mengembalikan luas bentuk."""
        pass


class PersegiPanjang(Bentuk):
    """Bentuk dengan panjang dan lebar."""

    def __init__(self, panjang, lebar):
        """Mengisi panjang dan lebar persegi panjang."""
        self.panjang = panjang
        self.lebar = lebar

    def hitung_luas(self):
        """Mengembalikan hasil panjang dikali lebar."""
        return self.panjang * self.lebar


class Lingkaran(Bentuk):
    """Bentuk dengan jari-jari."""

    def __init__(self, jari_jari):
        """Mengisi jari-jari lingkaran."""
        self.jari_jari = jari_jari

    def hitung_luas(self):
        """Mengembalikan luas lingkaran sederhana."""
        return 3.14 * self.jari_jari * self.jari_jari


bentuk_list = [PersegiPanjang(8, 5), Lingkaran(7)]

for bentuk in bentuk_list:
    print(f"Luas {bentuk.__class__.__name__}: {bentuk.hitung_luas():.2f}")
