"""Unit test fungsionalitas REST API Mahasiswa & Matakuliah."""
import unittest

from pyramid.config import Configurator
from pyramid.paster import get_appsettings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from webtest import TestApp

from pyramid_mahasiswa.models import (
    Mahasiswa,
    Matakuliah,
    get_tm_session,
)
from pyramid_mahasiswa.models.meta import Base

# Objek global yang diinisialisasi pada setUpModule.
engine = None
session_factory = None
app = None


def setUpModule():
    """Menyiapkan database SQLite in-memory untuk pengujian."""
    global engine, session_factory, app
    settings = get_appsettings('testing.ini')

    # Gunakan SQLite in-memory agar test tidak menyentuh database asli.
    settings['sqlalchemy.url'] = 'sqlite://'
    settings.pop('pyramid.includes', None)

    engine = create_engine('sqlite://')
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)

    config = Configurator(settings=settings)
    config.include('pyramid_tm')
    config.registry['dbsession_factory'] = session_factory
    config.add_request_method(
        lambda r: get_tm_session(session_factory, r.tm),
        'dbsession',
        reify=True,
    )
    config.include('pyramid_mahasiswa.routes')
    config.scan('pyramid_mahasiswa.views')
    app = TestApp(config.make_wsgi_app())

    dbsession = session_factory()
    dbsession.add_all([
        Mahasiswa(nim='12345', nama='Budi Santoso',
                  jurusan='Teknik Informatika'),
        Matakuliah(kode_mk='IF2110', nama_mk='Pemrograman Web',
                   sks=3, semester=3),
        Matakuliah(kode_mk='IF3140', nama_mk='Basis Data',
                   sks=4, semester=5),
    ])
    dbsession.commit()
    dbsession.close()


class MahasiswaApiTests(unittest.TestCase):
    """Pengujian endpoint /api/mahasiswa."""

    def test_list(self):
        resp = app.get('/api/mahasiswa')
        self.assertEqual(resp.status_int, 200)
        self.assertGreaterEqual(len(resp.json['mahasiswas']), 1)

    def test_detail(self):
        resp = app.get('/api/mahasiswa/1')
        self.assertEqual(resp.status_int, 200)
        self.assertEqual(resp.json['mahasiswa']['nim'], '12345')

    def test_detail_not_found(self):
        resp = app.get('/api/mahasiswa/999', status=404)
        self.assertEqual(resp.status_int, 404)

    def test_create(self):
        resp = app.post_json('/api/mahasiswa', {
            'nim': '11111',
            'nama': 'Test User',
            'jurusan': 'Informatika',
        })
        self.assertEqual(resp.status_int, 200)
        self.assertTrue(resp.json['success'])

    def test_create_invalid(self):
        resp = app.post_json(
            '/api/mahasiswa', {'nama': 'Tanpa NIM'}, status=400)
        self.assertEqual(resp.status_int, 400)

    def test_update(self):
        resp = app.put_json('/api/mahasiswa/1', {'jurusan': 'Informatika'})
        self.assertEqual(resp.status_int, 200)
        self.assertEqual(resp.json['mahasiswa']['jurusan'], 'Informatika')

    def test_delete_not_found(self):
        resp = app.delete('/api/mahasiswa/999', status=404)
        self.assertEqual(resp.status_int, 404)


class MatakuliahApiTests(unittest.TestCase):
    """Pengujian endpoint /api/matakuliah."""

    def test_list(self):
        resp = app.get('/api/matakuliah')
        self.assertEqual(resp.status_int, 200)
        self.assertGreaterEqual(len(resp.json['matakuliahs']), 2)

    def test_detail(self):
        resp = app.get('/api/matakuliah/1')
        self.assertEqual(resp.status_int, 200)
        self.assertEqual(resp.json['matakuliah']['kode_mk'], 'IF2110')

    def test_detail_not_found(self):
        resp = app.get('/api/matakuliah/999', status=404)
        self.assertEqual(resp.status_int, 404)

    def test_create(self):
        resp = app.post_json('/api/matakuliah', {
            'kode_mk': 'IF9999',
            'nama_mk': 'MK Uji',
            'sks': 3,
            'semester': 6,
        })
        self.assertEqual(resp.status_int, 200)
        self.assertTrue(resp.json['success'])

    def test_create_missing_field(self):
        resp = app.post_json('/api/matakuliah', {
            'kode_mk': 'IF8888',
            'nama_mk': 'Tanpa SKS',
        }, status=400)
        self.assertEqual(resp.status_int, 400)

    def test_create_zero_sks(self):
        resp = app.post_json('/api/matakuliah', {
            'kode_mk': 'IF7777',
            'nama_mk': 'SKS Nol',
            'sks': 0,
            'semester': 2,
        }, status=400)
        self.assertEqual(resp.status_int, 400)

    def test_create_negative_semester(self):
        resp = app.post_json('/api/matakuliah', {
            'kode_mk': 'IF6666',
            'nama_mk': 'Semester Negatif',
            'sks': 3,
            'semester': -1,
        }, status=400)
        self.assertEqual(resp.status_int, 400)

    def test_update(self):
        resp = app.put_json('/api/matakuliah/1', {
            'nama_mk': 'Pemrograman Web Lanjut',
            'sks': 4,
        })
        self.assertEqual(resp.status_int, 200)
        self.assertEqual(resp.json['matakuliah']['sks'], 4)

    def test_delete(self):
        resp = app.post_json('/api/matakuliah', {
            'kode_mk': 'IF5555',
            'nama_mk': 'Akan Dihapus',
            'sks': 2,
            'semester': 1,
        })
        mk_id = resp.json['matakuliah']['id']
        resp = app.delete(f'/api/matakuliah/{mk_id}')
        self.assertEqual(resp.status_int, 200)
        app.get(f'/api/matakuliah/{mk_id}', status=404)


if __name__ == '__main__':
    unittest.main()
