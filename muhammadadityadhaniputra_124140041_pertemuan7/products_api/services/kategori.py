from ..models.kategori import Kategori


class KategoriService:
    @staticmethod
    def get_all(dbsession):
        return dbsession.query(Kategori).order_by(Kategori.id).all()

    @staticmethod
    def get_by_id(dbsession, kategori_id):
        return dbsession.get(Kategori, kategori_id)

    @staticmethod
    def create(dbsession, data):
        kategori = Kategori(**data)
        dbsession.add(kategori)
        dbsession.flush()
        return kategori

    @staticmethod
    def update(dbsession, kategori, data):
        for field, value in data.items():
            setattr(kategori, field, value)
        dbsession.flush()
        return kategori

    @staticmethod
    def delete(dbsession, kategori):
        dbsession.delete(kategori)
        dbsession.flush()
