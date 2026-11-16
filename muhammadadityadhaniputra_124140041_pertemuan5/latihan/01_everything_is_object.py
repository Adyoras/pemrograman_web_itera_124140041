angka = 42
pesan = "Praktikum Pemrograman Web ITERA"
daftar_nilai = [85, 90, 78]

print("Tipe angka       :", type(angka))
print("Class angka      :", angka.__class__)
print("Tipe pesan       :", type(pesan))
print("Class daftar nilai:", daftar_nilai.__class__)
print("Huruf besar      :", pesan.upper())
print("Pecah kata       :", pesan.split())


def salam():
    """Mengembalikan salam sederhana."""
    return "Halo dari fungsi!"


print("Tipe fungsi salam:", type(salam))
print(salam())
