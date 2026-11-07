PI = 3.14159


def luas_persegi(sisi: float) -> float:
    """Mengembalikan luas persegi dari sisi yang diberikan."""
    return sisi * sisi


def keliling_persegi(sisi: float) -> float:
    """Mengembalikan keliling persegi dari sisi yang diberikan."""
    return 4 * sisi


def luas_persegi_panjang(panjang: float, lebar: float) -> float:
    """Mengembalikan luas persegi panjang dari panjang dan lebar."""
    return panjang * lebar


def keliling_persegi_panjang(panjang: float, lebar: float) -> float:
    """Mengembalikan keliling persegi panjang dari panjang dan lebar."""
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari: float) -> float:
    """Mengembalikan luas lingkaran dari jari-jari yang diberikan."""
    return PI * jari_jari**2


def keliling_lingkaran(jari_jari: float) -> float:
    """Mengembalikan keliling lingkaran dari jari-jari yang diberikan."""
    return 2 * PI * jari_jari


def celsius_ke_fahrenheit(suhu_celsius: float) -> float:
    """Mengembalikan suhu Fahrenheit dari nilai Celsius."""
    return (suhu_celsius * 9 / 5) + 32


def celsius_ke_kelvin(suhu_celsius: float) -> float:
    """Mengembalikan suhu Kelvin dari nilai Celsius."""
    return suhu_celsius + 273.15
