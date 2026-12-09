import os

from dotenv import load_dotenv
from pyramid.config import Configurator
from sqlalchemy import engine_from_config
import zope.sqlalchemy

from .models import Base, DBSession
from .models import Kategori, Produk


def get_dbsession(request):
    session = DBSession()
    zope.sqlalchemy.register(session, transaction_manager=request.tm)
    request.add_finished_callback(lambda request: DBSession.remove())
    return session


def main(global_config, **settings):
    load_dotenv()
    if not settings.get("dbengine"):
        settings["sqlalchemy.url"] = os.getenv(
            "DATABASE_URL", settings.get("sqlalchemy.url")
        )
        engine = engine_from_config(settings, "sqlalchemy.")
    else:
        engine = settings["dbengine"]

    DBSession.configure(bind=engine)

    with Configurator(settings=settings) as config:
        config.include("pyramid_tm")
        config.add_request_method(get_dbsession, "dbsession", reify=True)
        config.include(".routes")
        config.scan("products_api.views")
        return config.make_wsgi_app()
