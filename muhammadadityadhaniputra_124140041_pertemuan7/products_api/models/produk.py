from sqlalchemy import Column, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship

from .meta import Base


class Produk(Base):
    __tablename__ = "produk"

    id = Column(Integer, primary_key=True)
    nama = Column(String(100), nullable=False)
    deskripsi = Column(Text, nullable=True)
    harga = Column(Numeric(10, 2), nullable=False)
    stok = Column(Integer, nullable=False, default=0)
    kategori_id = Column(Integer, ForeignKey("kategori.id"), nullable=False)
    kategori = relationship("Kategori", back_populates="produk")
