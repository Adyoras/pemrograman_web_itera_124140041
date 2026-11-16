class Member:
    """Menyimpan identitas anggota perpustakaan."""

    def __init__(self, member_id, nama):
        """Membuat anggota dengan ID dan nama."""
        self.member_id = member_id
        self.nama = nama

    def __str__(self):
        """Mengembalikan nama anggota untuk ditampilkan."""
        return f"{self.nama} ({self.member_id})"
