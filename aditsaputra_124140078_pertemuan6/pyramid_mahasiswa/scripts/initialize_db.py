"""Skrip inisialisasi dan seeding data awal database."""
import argparse
import sys
from datetime import date

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import IntegrityError, OperationalError

from .. import models


def setup_models(dbsession):
    """Menambahkan data awal (seeding) mahasiswa dan matakuliah.

    Fungsi ini bersifat idempotent: data yang sudah ada (dicek berdasarkan
    kolom unik ``nim`` dan ``kode_mk``) dilewati, sehingga skrip aman
    dijalankan berulang kali tanpa memicu pelanggaran constraint UNIQUE
    maupun menduplikasi baris.
    """
    daftar_mahasiswa = [
        models.Mahasiswa(
            nim='12345',
            nama='Budi Santoso',
            jurusan='Teknik Informatika',
            tanggal_lahir=date(2000, 5, 15),
            alamat='Jl. Merdeka No. 123, Bandung',
        ),
        models.Mahasiswa(
            nim='54321',
            nama='Siti Aminah',
            jurusan='Sistem Informasi',
            tanggal_lahir=date(2001, 8, 22),
            alamat='Jl. Mawar No. 45, Jakarta',
        ),
    ]

    daftar_matakuliah = [
        models.Matakuliah(
            kode_mk='IF25-22014',
            nama_mk='Pengembangan Aplikasi Web',
            sks=3,
            semester=5,
        ),
        models.Matakuliah(
            kode_mk='IF25-21012',
            nama_mk='Basis Data',
            sks=3,
            semester=3,
        ),
        models.Matakuliah(
            kode_mk='IF25-12003',
            nama_mk='Algoritma dan Struktur Data',
            sks=4,
            semester=3,
        ),
    ]

    # Hanya tambahkan mahasiswa yang NIM-nya belum ada di database.
    nim_terdaftar = {
        nim for (nim,) in dbsession.query(models.Mahasiswa.nim).all()
    }
    for mahasiswa in daftar_mahasiswa:
        if mahasiswa.nim not in nim_terdaftar:
            dbsession.add(mahasiswa)

    # Hanya tambahkan matakuliah yang kode_mk-nya belum ada di database.
    kode_terdaftar = {
        kode for (kode,) in dbsession.query(models.Matakuliah.kode_mk).all()
    }
    for matakuliah in daftar_matakuliah:
        if matakuliah.kode_mk not in kode_terdaftar:
            dbsession.add(matakuliah)


def parse_args(argv):
    """Parsing argumen command line."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    """Entry point skrip seeding."""
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
            print('Berhasil memasukkan data seeding awal '
                  '(mahasiswa & matakuliah)!')
    except OperationalError:
        print('Pyramid gagal terhubung ke database SQL.')
        print('Pastikan service PostgreSQL berjalan dan connection '
              'string di development.ini benar.')
        raise SystemExit(1)
    except IntegrityError as exc:
        print('Seeding dibatalkan karena melanggar constraint database:')
        print(exc)
        raise SystemExit(1)


if __name__ == '__main__':
    main()
