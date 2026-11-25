from datetime import datetime

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Mahasiswa


def _ambil_json(request):
    """Mengambil data JSON dari request."""
    try:
        data = request.json_body
    except ValueError:
        return None, HTTPBadRequest(
            json_body={"error": "Body harus berupa JSON."}
        )

    if not isinstance(data, dict):
        return None, HTTPBadRequest(
            json_body={"error": "Body harus berupa objek JSON."}
        )
    return data, None


def _tanggal_lahir(nilai):
    """Mengubah tanggal YYYY-MM-DD menjadi objek date."""
    if not nilai:
        return None
    return datetime.strptime(nilai, "%Y-%m-%d").date()


@view_config(route_name="mahasiswa_list", renderer="json")
def mahasiswa_list(request):
    """Mengambil semua data mahasiswa."""
    daftar = request.dbsession.query(Mahasiswa).order_by(Mahasiswa.id).all()
    return {"mahasiswas": [mahasiswa.to_dict() for mahasiswa in daftar]}


@view_config(route_name="mahasiswa_detail", renderer="json")
def mahasiswa_detail(request):
    """Mengambil satu mahasiswa berdasarkan ID."""
    mahasiswa = request.dbsession.get(Mahasiswa, int(request.matchdict["id"]))
    if mahasiswa is None:
        return HTTPNotFound(json_body={"error": "Mahasiswa tidak ditemukan."})
    return {"mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_add", renderer="json")
def mahasiswa_add(request):
    """Menambahkan data mahasiswa."""
    data, error = _ambil_json(request)
    if error:
        return error

    for kolom in ("nim", "nama", "jurusan"):
        if not isinstance(data.get(kolom), str) or not data[kolom].strip():
            return HTTPBadRequest(
                json_body={"error": f"Field {kolom} wajib diisi."}
            )

    try:
        tanggal = _tanggal_lahir(data.get("tanggal_lahir"))
    except (TypeError, ValueError):
        return HTTPBadRequest(
            json_body={"error": "Format tanggal lahir harus YYYY-MM-DD."}
        )

    mahasiswa = Mahasiswa(
        nim=data["nim"].strip(),
        nama=data["nama"].strip(),
        jurusan=data["jurusan"].strip(),
        tanggal_lahir=tanggal,
        alamat=data.get("alamat"),
    )
    request.dbsession.add(mahasiswa)

    try:
        request.dbsession.commit()
    except IntegrityError:
        request.dbsession.rollback()
        return HTTPBadRequest(json_body={"error": "NIM sudah digunakan."})

    return {"success": True, "mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_update", renderer="json")
def mahasiswa_update(request):
    """Memperbarui data mahasiswa berdasarkan ID."""
    mahasiswa = request.dbsession.get(Mahasiswa, int(request.matchdict["id"]))
    if mahasiswa is None:
        return HTTPNotFound(json_body={"error": "Mahasiswa tidak ditemukan."})

    data, error = _ambil_json(request)
    if error:
        return error

    for kolom in ("nim", "nama", "jurusan", "alamat"):
        if kolom in data:
            setattr(mahasiswa, kolom, data[kolom])

    if "tanggal_lahir" in data:
        try:
            mahasiswa.tanggal_lahir = _tanggal_lahir(data["tanggal_lahir"])
        except (TypeError, ValueError):
            return HTTPBadRequest(
                json_body={"error": "Format tanggal lahir harus YYYY-MM-DD."}
            )

    try:
        request.dbsession.commit()
    except IntegrityError:
        request.dbsession.rollback()
        return HTTPBadRequest(json_body={"error": "NIM sudah digunakan."})

    return {"success": True, "mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_delete", renderer="json")
def mahasiswa_delete(request):
    """Menghapus mahasiswa berdasarkan ID."""
    mahasiswa = request.dbsession.get(Mahasiswa, int(request.matchdict["id"]))
    if mahasiswa is None:
        return HTTPNotFound(json_body={"error": "Mahasiswa tidak ditemukan."})

    request.dbsession.delete(mahasiswa)
    request.dbsession.commit()
    return {"success": True, "message": "Data mahasiswa berhasil dihapus."}
