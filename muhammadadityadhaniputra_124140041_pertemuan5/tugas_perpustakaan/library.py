class Library:
    """Menyimpan dan mengelola koleksi item perpustakaan."""

    def __init__(self):
        """Membuat koleksi perpustakaan yang masih kosong."""
        self.__koleksi = []

    def tambah_item(self, item):
        """Menambahkan item jika ID-nya belum digunakan."""
        for item_lama in self.__koleksi:
            if item_lama.item_id == item.item_id:
                print(f"ID {item.item_id} sudah digunakan.")
                return False

        self.__koleksi.append(item)
        print(f"Item ditambahkan: {item.get_detail()}")
        return True

    def tampilkan_item_tersedia(self):
        """Menampilkan semua item yang dapat dipinjam."""
        jumlah_item = 0
        for item in self.__koleksi:
            if item.tersedia:
                print(item.get_detail())
                jumlah_item += 1

        if jumlah_item == 0:
            print("Tidak ada item yang tersedia.")

    def cari_item(self, kata_kunci):
        """Mencari item berdasarkan bagian judul atau ID."""
        kata_kunci = kata_kunci.lower()
        hasil = []
        for item in self.__koleksi:
            if (
                kata_kunci in item.judul.lower()
                or kata_kunci in item.item_id.lower()
            ):
                hasil.append(item)
        return hasil
