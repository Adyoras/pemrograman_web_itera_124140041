from ..models.kategori import Kategori
from ..models.produk import Produk


class ProdukService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Produk).order_by(Produk.id).all()

    @staticmethod
    def get_by_id(dbsession, produk_id):
        return dbsession.get(Produk, produk_id)

    @staticmethod
    def get_kategori(dbsession, kategori_id):
        return dbsession.get(Kategori, kategori_id)

    @staticmethod
    def create(dbsession, data):
        produk = Produk(**data)
        dbsession.add(produk)
        dbsession.flush()
        return produk

    @staticmethod
    def update(dbsession, produk, data):
        for field, value in data.items():
            setattr(produk, field, value)
        dbsession.flush()
        return produk

    @staticmethod
    def delete(dbsession, produk):
        dbsession.delete(produk)
        dbsession.flush()
