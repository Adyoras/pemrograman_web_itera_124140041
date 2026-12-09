from setuptools import find_packages, setup


setup(
    name="toko-api",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "pyramid>=2.0",
        "pyramid-tm>=2.5",
        "SQLAlchemy>=2.0,<2.1",
        "alembic>=1.13",
        "psycopg2-binary>=2.9",
        "marshmallow>=3.19,<4",
        "python-dotenv>=1.0",
        "zope.sqlalchemy>=3.1",
        "waitress>=3.0",
    ],
    extras_require={"testing": ["pytest>=7.4", "webtest>=3.0"]},
    entry_points={
        "paste.app_factory": ["main = products_api:main"],
    },
)
