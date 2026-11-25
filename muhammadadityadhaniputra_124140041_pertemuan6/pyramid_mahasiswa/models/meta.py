from sqlalchemy import engine_from_config
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker


Base = declarative_base()
DBSession = scoped_session(sessionmaker())


def get_engine(settings, prefix="sqlalchemy."):
    """Membuat koneksi database dari pengaturan Pyramid."""
    return engine_from_config(settings, prefix)
