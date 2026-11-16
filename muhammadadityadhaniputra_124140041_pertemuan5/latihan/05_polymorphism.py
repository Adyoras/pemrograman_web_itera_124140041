class MetodePembayaran:
    """Dasar untuk metode pembayaran yang memiliki cara bayar sendiri."""

    def bayar(self, jumlah):
        """Menampilkan proses pembayaran."""
        raise NotImplementedError


class Tunai(MetodePembayaran):
    """Pembayaran dengan uang tunai."""

    def bayar(self, jumlah):
        """Menampilkan jumlah pembayaran tunai."""
        print(f"Bayar tunai: Rp {jumlah:,.0f}")


class TransferBank(MetodePembayaran):
    """Pembayaran melalui transfer bank."""

    def bayar(self, jumlah):
        """Menampilkan jumlah pembayaran melalui transfer."""
        print(f"Transfer bank: Rp {jumlah:,.0f}")


metode_pembayaran = [Tunai(), TransferBank()]

for metode in metode_pembayaran:
    metode.bayar(75000)
