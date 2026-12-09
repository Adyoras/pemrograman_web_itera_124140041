from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from .meta import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id = Column(Integer, primary_key=True)
    nama = Column(String(80), nullable=False, unique=True)
    deskripsi = Column(Text, nullable=True)
    produk = relationship(
        "Produk", back_populates="kategori", cascade="all, delete-orphan"
    )
