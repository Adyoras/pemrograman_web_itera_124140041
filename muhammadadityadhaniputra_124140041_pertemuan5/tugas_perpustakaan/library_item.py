from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Dasar item yang disimpan di perpustakaan."""

    def __init__(self, item_id, judul):
        """Menyimpan ID dan judul item."""
        self._item_id = item_id
        self._judul = judul
        self.__dipinjam = False

    @property
    def item_id(self):
        """Mengembalikan ID item."""
        return self._item_id

    @property
    def judul(self):
        """Mengembalikan judul item."""
        return self._judul

    @property
    def tersedia(self):
        """Mengembalikan status ketersediaan item."""
        return not self.__dipinjam

    def pinjam(self):
        """Mengubah status item menjadi dipinjam jika tersedia."""
        if not self.__dipinjam:
            self.__dipinjam = True
            return True
        return False

    @abstractmethod
    def get_detail(self):
        """Mengembalikan informasi item untuk ditampilkan."""
        pass


class Book(LibraryItem):
    """Item buku dengan informasi penulis."""

    def __init__(self, item_id, judul, penulis):
        """Menyimpan ID, judul, dan penulis buku."""
        super().__init__(item_id, judul)
        self.penulis = penulis

    def get_detail(self):
        """Mengembalikan detail buku dan status ketersediaannya."""
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return (
            f"[Buku] {self.item_id} | {self.judul} | "
            f"Penulis: {self.penulis} | {status}"
        )


class Magazine(LibraryItem):
    """Item majalah dengan informasi edisi."""

    def __init__(self, item_id, judul, edisi):
        """Menyimpan ID, judul, dan edisi majalah."""
        super().__init__(item_id, judul)
        self.edisi = edisi

    def get_detail(self):
        """Mengembalikan detail majalah dan status ketersediaannya."""
        status = "Tersedia" if self.tersedia else "Dipinjam"
        return (
            f"[Majalah] {self.item_id} | {self.judul} | "
            f"Edisi: {self.edisi} | {status}"
        )
