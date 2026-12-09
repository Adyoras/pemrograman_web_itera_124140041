from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.kategori import KategoriSchema
from ..services.kategori import KategoriService


@view_config(route_name="kategori_list", renderer="json")
def get_kategori(request):
    kategori = KategoriService.get_all(request.dbsession)
    return KategoriSchema(many=True).dump(kategori)


@view_config(route_name="kategori_list", request_method="POST", renderer="json")
def create_kategori(request):
    try:
        data = KategoriSchema().load(request.json_body)
    except ValueError:
        request.response.status = 400
        return {"errors": {"body": ["JSON tidak valid"]}}
    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}

    kategori = KategoriService.create(request.dbsession, data)
    request.response.status = 201
    return KategoriSchema().dump(kategori)


@view_config(route_name="kategori_detail", request_method="GET", renderer="json")
def get_kategori_detail(request):
    kategori = KategoriService.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if kategori is None:
        request.response.status = 404
        return {"error": "Kategori tidak ditemukan"}
    return KategoriSchema().dump(kategori)


@view_config(route_name="kategori_detail", request_method="PUT", renderer="json")
def update_kategori(request):
    kategori = KategoriService.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if kategori is None:
        request.response.status = 404
        return {"error": "Kategori tidak ditemukan"}

    try:
        data = KategoriSchema().load(request.json_body, partial=True)
    except ValueError:
        request.response.status = 400
        return {"errors": {"body": ["JSON tidak valid"]}}
    except ValidationError as error:
        request.response.status = 400
        return {"errors": error.messages}

    if not data:
        request.response.status = 400
        return {"errors": {"body": ["Tidak ada data untuk diubah"]}}

    kategori = KategoriService.update(request.dbsession, kategori, data)
    return KategoriSchema().dump(kategori)


@view_config(route_name="kategori_detail", request_method="DELETE")
def delete_kategori(request):
    kategori = KategoriService.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if kategori is None:
        request.response.status = 404
        return {"error": "Kategori tidak ditemukan"}

    KategoriService.delete(request.dbsession, kategori)
    return HTTPNoContent()
