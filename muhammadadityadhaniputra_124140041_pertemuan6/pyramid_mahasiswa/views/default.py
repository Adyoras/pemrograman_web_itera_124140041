from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home(request):
    """Menampilkan daftar API yang tersedia."""
    return {
        "message": "API Mahasiswa dan Matakuliah",
        "endpoints": ["/api/mahasiswa", "/api/matakuliah"],
    }
