mahasiswa = [
    {
        "nama": "Andi Putra",
        "nim": "124140101",
        "nilai_uts": 85,
        "nilai_uas": 90,
        "nilai_tugas": 88,
    },
    {
        "nama": "Budi Santoso",
        "nim": "124140102",
        "nilai_uts": 70,
        "nilai_uas": 75,
        "nilai_tugas": 80,
    },
    {
        "nama": "Citra Lestari",
        "nim": "124140103",
        "nilai_uts": 60,
        "nilai_uas": 68,
        "nilai_tugas": 70,
    },
    {
        "nama": "Dewi Anggraini",
        "nim": "124140104",
        "nilai_uts": 55,
        "nilai_uas": 50,
        "nilai_tugas": 58,
    },
    {
        "nama": "Eko Pratama",
        "nim": "124140105",
        "nilai_uts": 40,
        "nilai_uas": 45,
        "nilai_tugas": 42,
    },
]


def hitung_nilai_akhir(data_mahasiswa: dict) -> float:
    """Mengembalikan nilai akhir dari nilai UTS, UAS, dan tugas mahasiswa."""
    return (
        0.30 * data_mahasiswa["nilai_uts"]
        + 0.40 * data_mahasiswa["nilai_uas"]
        + 0.30 * data_mahasiswa["nilai_tugas"]
    )


def tentukan_grade(nilai_akhir: float) -> str:
    """Mengembalikan grade A sampai E untuk nilai akhir yang diberikan."""
    if nilai_akhir >= 80:
        return "A"
    if nilai_akhir >= 70:
        return "B"
    if nilai_akhir >= 60:
        return "C"
    if nilai_akhir >= 50:
        return "D"
    return "E"


for data in mahasiswa:
    data["nilai_akhir"] = hitung_nilai_akhir(data)
    data["grade"] = tentukan_grade(data["nilai_akhir"])

print("DAFTAR NILAI MAHASISWA")
print(f"{'Nama':<18} {'NIM':<12} {'Nilai Akhir':>12} {'Grade':>7}")
print("-" * 52)

for data in mahasiswa:
    print(
        f"{data['nama']:<18} {data['nim']:<12} "
        f"{data['nilai_akhir']:>12.2f} {data['grade']:>7}"
    )

nilai_tertinggi = max(mahasiswa, key=lambda data: data["nilai_akhir"])
nilai_terendah = min(mahasiswa, key=lambda data: data["nilai_akhir"])

print("\nNILAI TERTINGGI")
print(
    f"{nilai_tertinggi['nama']} - {nilai_tertinggi['nilai_akhir']:.2f} "
    f"(Grade {nilai_tertinggi['grade']})"
)
print("NILAI TERENDAH")
print(
    f"{nilai_terendah['nama']} - {nilai_terendah['nilai_akhir']:.2f} "
    f"(Grade {nilai_terendah['grade']})"
)
