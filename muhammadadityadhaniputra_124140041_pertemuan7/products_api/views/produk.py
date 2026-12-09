from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.produk import ProdukSchema
from ..services.produk import ProdukService


@view_config(route_name="produk_list", renderer="json")
def get_produk(request):
    produk = ProdukService.get_all(request.dbsession)
    return ProdukSchema(many=True).dump(produk)


@view_config(route_name="produk_list", request_method="POST", renderer="json")
def create_produk(request):
    try:
        data = ProdukSchema().load(request.json_body)
    except ValueError:
        request.response.status = 400
        return {"errors": {"body": ["JSON tidak valid"]}}
    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}

    kategori = ProdukService.get_kategori(request.dbsession, data["kategori_id"])
    if kategori is None:
        request.response.status = 400
        return {"errors": {"kategori_id": ["Kategori tidak ditemukan"]}}

    produk = ProdukService.create(request.dbsession, data)
    request.response.status = 201
    return ProdukSchema().dump(produk)


@view_config(route_name="produk_detail", request_method="GET", renderer="json")
def get_produk_detail(request):
    produk = ProdukService.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if produk is None:
        request.response.status = 404
        return {"error": "Produk tidak ditemukan"}
    return ProdukSchema().dump(produk)


@view_config(route_name="produk_detail", request_method="PUT", renderer="json")
def update_produk(request):
    produk = ProdukService.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if produk is None:
        request.response.status = 404
        return {"error": "Produk tidak ditemukan"}

    try:
        data = ProdukSchema().load(request.json_body, partial=True)
    except ValueError:
        request.response.status = 400
        return {"errors": {"body": ["JSON tidak valid"]}}
    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}

    if not data:
        request.response.status = 400
        return {"errors": {"body": ["Tidak ada data untuk diubah"]}}

    if "kategori_id" in data:
        kategori = ProdukService.get_kategori(request.dbsession, data["kategori_id"])
        if kategori is None:
            request.response.status = 400
            return {"errors": {"kategori_id": ["Kategori tidak ditemukan"]}}

    produk = ProdukService.update(request.dbsession, produk, data)
    return ProdukSchema().dump(produk)


@view_config(route_name="produk_detail", request_method="DELETE")
def delete_produk(request):
    produk = ProdukService.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if produk is None:
        request.response.status = 404
        return {"error": "Produk tidak ditemukan"}

    ProdukService.delete(request.dbsession, produk)
    return HTTPNoContent()
