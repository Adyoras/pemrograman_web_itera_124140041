import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from webtest import TestApp

from products_api import main
from products_api.models import Base


@pytest.fixture

def app():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    wsgi_app = main({}, **{"dbengine": engine, "sqlalchemy.url": "sqlite://"})
    test_app = TestApp(wsgi_app)
    yield test_app
    test_app.reset()
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture

def kategori_id(app):
    response = app.post_json(
        "/api/v1/kategori",
        {"nama": "Elektronik", "deskripsi": "Barang elektronik"},
    )
    return response.json["id"]
