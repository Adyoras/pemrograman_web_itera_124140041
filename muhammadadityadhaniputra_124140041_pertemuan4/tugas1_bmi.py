berat_badan = 62
tinggi_badan = 1.65

nilai_bmi = berat_badan / (tinggi_badan * tinggi_badan)

if nilai_bmi < 18.5:
    kategori = "Berat badan kurang"
elif nilai_bmi < 25:
    kategori = "Berat badan normal"
elif nilai_bmi < 30:
    kategori = "Berat badan berlebih"
else:
    kategori = "Obesitas"

print("HASIL PERHITUNGAN BMI")
print(f"Berat badan : {berat_badan} kg")
print(f"Tinggi badan: {tinggi_badan:.2f} m")
print(f"Nilai BMI   : {nilai_bmi:.2f}")
print(f"Kategori    : {kategori}")
