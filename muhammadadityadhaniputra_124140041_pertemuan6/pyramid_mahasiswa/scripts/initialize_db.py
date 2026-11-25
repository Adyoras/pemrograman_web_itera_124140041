import argparse
import sys
from datetime import date

from pyramid.paster import get_appsettings

from pyramid_mahasiswa.models import (
    DBSession,
    Mahasiswa,
    Matakuliah,
    get_engine,
)


def main(argv=None):
    """Mengisi beberapa data contoh ke database."""
    argv = argv or sys.argv
    parser = argparse.ArgumentParser()
    parser.add_argument("config_uri", help="Contoh: development.ini")
    args = parser.parse_args(argv[1:])

    settings = get_appsettings(args.config_uri)
    engine = get_engine(settings)
    DBSession.configure(bind=engine)
    session = DBSession()

    if session.query(Mahasiswa).count() == 0:
        session.add_all(
            [
                Mahasiswa(
                    nim="124140041",
                    nama="Muhammad Aditya Dhani Putra",
                    jurusan="Teknik Informatika",
                    tanggal_lahir=date(2004, 1, 1),
                    alamat="Lampung",
                ),
                Mahasiswa(
                    nim="124140042",
                    nama="Siti Aminah",
                    jurusan="Teknik Informatika",
                    tanggal_lahir=date(2004, 5, 10),
                    alamat="Lampung",
                ),
            ]
        )

    if session.query(Matakuliah).count() == 0:
        session.add_all(
            [
                Matakuliah(
                    kode_mk="IF2110",
                    nama_mk="Pemrograman Web",
                    sks=3,
                    semester=3,
                ),
                Matakuliah(
                    kode_mk="IF2120",
                    nama_mk="Basis Data",
                    sks=3,
                    semester=3,
                ),
                Matakuliah(
                    kode_mk="IF3140",
                    nama_mk="Rekayasa Perangkat Lunak",
                    sks=4,
                    semester=5,
                ),
            ]
        )

    session.commit()
    print("Data contoh berhasil disiapkan.")
    DBSession.remove()
    engine.dispose()


if __name__ == "__main__":
    main()
