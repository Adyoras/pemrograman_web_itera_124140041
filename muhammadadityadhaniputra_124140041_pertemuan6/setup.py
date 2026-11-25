from setuptools import find_packages, setup


setup(
    name="pyramid-mahasiswa",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "pyramid>=2.0",
        "SQLAlchemy>=2.0,<2.1",
        "alembic>=1.13",
        "psycopg2-binary>=2.9",
        "waitress>=3.0",
    ],

    entry_points={
        "paste.app_factory": ["main = pyramid_mahasiswa:main"],
        "console_scripts": [
            "initialize_db = pyramid_mahasiswa.scripts.initialize_db:main"
        ],
    },
)
