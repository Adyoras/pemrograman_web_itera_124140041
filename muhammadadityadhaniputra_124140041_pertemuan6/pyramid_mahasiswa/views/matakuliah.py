from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Matakuliah


KOLOM_MATAKULIAH = ("kode_mk", "nama_mk", "sks", "semester")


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


def _validasi_data(data, wajib=False):
    """Memeriksa field mata kuliah dan nilai SKS serta semester."""
    if wajib:
        for kolom in KOLOM_MATAKULIAH:
            if kolom not in data:
                return f"Field {kolom} wajib diisi."

    for kolom in ("kode_mk", "nama_mk"):
        if kolom in data:
            if not isinstance(data[kolom], str) or not data[kolom].strip():
                return f"Field {kolom} tidak boleh kosong."
            data[kolom] = data[kolom].strip()

    for kolom in ("sks", "semester"):
        if kolom in data:
            nilai = data[kolom]
            if isinstance(nilai, bool):
                return f"Field {kolom} harus berupa bilangan bulat positif."
            try:
                nilai_baru = int(nilai)
            except (TypeError, ValueError):
                return f"Field {kolom} harus berupa bilangan bulat positif."
            if str(nilai).strip() != str(nilai_baru) or nilai_baru <= 0:
                return f"Field {kolom} harus berupa bilangan bulat positif."
            data[kolom] = nilai_baru

    return None


@view_config(route_name="matakuliah_list", renderer="json")
def matakuliah_list(request):
    """Mengambil semua data mata kuliah."""
    daftar = request.dbsession.query(Matakuliah).order_by(Matakuliah.id).all()
    return {"matakuliah": [matakuliah.to_dict() for matakuliah in daftar]}


@view_config(route_name="matakuliah_detail", renderer="json")
def matakuliah_detail(request):
    """Mengambil mata kuliah berdasarkan ID."""
    matakuliah_id = int(request.matchdict["id"])
    matakuliah = request.dbsession.get(Matakuliah, matakuliah_id)
    if matakuliah is None:
        return HTTPNotFound(json_body={"error": "Matakuliah tidak ditemukan."})
    return {"matakuliah": matakuliah.to_dict()}


@view_config(route_name="matakuliah_add", renderer="json")
def matakuliah_add(request):
    """Menambahkan data mata kuliah baru."""
    data, error = _ambil_json(request)
    if error:
        return error

    pesan = _validasi_data(data, wajib=True)
    if pesan:
        return HTTPBadRequest(json_body={"error": pesan})

    matakuliah = Matakuliah(**data)
    request.dbsession.add(matakuliah)
    try:
        request.dbsession.commit()
    except IntegrityError:
        request.dbsession.rollback()
        return HTTPBadRequest(
            json_body={"error": "Kode mata kuliah sudah digunakan."}
        )

    return {"success": True, "matakuliah": matakuliah.to_dict()}


@view_config(route_name="matakuliah_update", renderer="json")
def matakuliah_update(request):
    """Memperbarui data mata kuliah berdasarkan ID."""
    matakuliah_id = int(request.matchdict["id"])
    matakuliah = request.dbsession.get(Matakuliah, matakuliah_id)
    if matakuliah is None:
        return HTTPNotFound(json_body={"error": "Matakuliah tidak ditemukan."})

    data, error = _ambil_json(request)
    if error:
        return error
    if not any(kolom in data for kolom in KOLOM_MATAKULIAH):
        return HTTPBadRequest(
            json_body={"error": "Tidak ada data yang diubah."}
        )

    pesan = _validasi_data(data)
    if pesan:
        return HTTPBadRequest(json_body={"error": pesan})

    for kolom in KOLOM_MATAKULIAH:
        if kolom in data:
            setattr(matakuliah, kolom, data[kolom])

    try:
        request.dbsession.commit()
    except IntegrityError:
        request.dbsession.rollback()
        return HTTPBadRequest(
            json_body={"error": "Kode mata kuliah sudah digunakan."}
        )

    return {"success": True, "matakuliah": matakuliah.to_dict()}


@view_config(route_name="matakuliah_delete", renderer="json")
def matakuliah_delete(request):
    """Menghapus mata kuliah berdasarkan ID."""
    matakuliah_id = int(request.matchdict["id"])
    matakuliah = request.dbsession.get(Matakuliah, matakuliah_id)
    if matakuliah is None:
        return HTTPNotFound(json_body={"error": "Matakuliah tidak ditemukan."})

    request.dbsession.delete(matakuliah)
    request.dbsession.commit()
    return {"success": True, "message": "Data matakuliah berhasil dihapus."}
