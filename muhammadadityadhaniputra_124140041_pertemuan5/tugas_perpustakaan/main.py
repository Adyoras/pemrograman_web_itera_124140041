from library import Library
from library_item import Book, Magazine
from member import Member

perpustakaan = Library()
anggota = Member("A001", "Aditya")

buku_python = Book("B001", "Belajar Python Dasar", "Andi Wijaya")
buku_web = Book("B002", "Pemrograman Web", "Dina Putri")
majalah = Magazine("M001", "Teknologi Hari Ini", "Edisi 12")

print("Anggota:", anggota)
print("\nMENAMBAHKAN ITEM")
perpustakaan.tambah_item(buku_python)
perpustakaan.tambah_item(buku_web)
perpustakaan.tambah_item(majalah)

print("\nKATALOG ITEM TERSEDIA")
perpustakaan.tampilkan_item_tersedia()

print("\nPENCARIAN BERDASARKAN JUDUL")
for item in perpustakaan.cari_item("Python"):
    print(item.get_detail())

print("\nPENCARIAN BERDASARKAN ID")
for item in perpustakaan.cari_item("M001"):
    print(item.get_detail())

print("\nSTATUS SETELAH BUKU DIPINJAM")
buku_python.pinjam()
print(buku_python.get_detail())
print("\nKATALOG ITEM TERSEDIA")
perpustakaan.tampilkan_item_tersedia()
