import math_operations as operasi
from math_operations import celsius_ke_fahrenheit, celsius_ke_kelvin

sisi = 4
panjang = 8
lebar = 5
jari_jari = 7
suhu_celsius = 25

print("PERSEGI")
print(f"Sisi       : {sisi} cm")
print(f"Luas       : {operasi.luas_persegi(sisi):.2f} cm2")
print(f"Keliling   : {operasi.keliling_persegi(sisi):.2f} cm")

print("\nPERSEGI PANJANG")
print(f"Panjang    : {panjang} cm")
print(f"Lebar      : {lebar} cm")
print(f"Luas       : {operasi.luas_persegi_panjang(panjang, lebar):.2f} cm2")
print(
    f"Keliling   : "
    f"{operasi.keliling_persegi_panjang(panjang, lebar):.2f} cm"
)

print("\nLINGKARAN")
print(f"Jari-jari  : {jari_jari} cm")
print(f"Luas       : {operasi.luas_lingkaran(jari_jari):.2f} cm2")
print(f"Keliling   : {operasi.keliling_lingkaran(jari_jari):.2f} cm")
print(f"Konstanta π: {operasi.PI}")

print("\nKONVERSI SUHU")
print(f"Celsius    : {suhu_celsius:.2f} °C")
print(f"Fahrenheit : {celsius_ke_fahrenheit(suhu_celsius):.2f} °F")
print(f"Kelvin     : {celsius_ke_kelvin(suhu_celsius):.2f} K")
