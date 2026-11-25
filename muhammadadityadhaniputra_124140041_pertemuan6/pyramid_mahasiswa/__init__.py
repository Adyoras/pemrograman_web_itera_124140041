from pyramid.config import Configurator

from .models import DBSession, get_engine


def get_dbsession(request):
    """Membuka session database untuk satu request."""
    session = DBSession()
    request.add_finished_callback(lambda request: DBSession.remove())
    return session


def main(global_config, **settings):
    """Menyiapkan database dan konfigurasi aplikasi Pyramid."""
    engine = get_engine(settings)
    DBSession.configure(bind=engine)

    with Configurator(settings=settings) as config:
        config.add_request_method(get_dbsession, "dbsession", reify=True)
        config.include("pyramid_mahasiswa.routes")
        config.scan("pyramid_mahasiswa.views")
        return config.make_wsgi_app()
