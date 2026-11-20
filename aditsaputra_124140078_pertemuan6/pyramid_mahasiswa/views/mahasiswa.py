"""View controller CRUD untuk data mahasiswa."""
import datetime

from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
)
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Mahasiswa


def _parse_id(raw_id):
    """Mengubah ID dari URL (string) menjadi integer.

    Mengembalikan None bila ID bukan bilangan bulat yang valid.
    """
    try:
        return int(raw_id)
    except (TypeError, ValueError):
        return None


@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request):
    """READ ALL: Menampilkan seluruh daftar mahasiswa."""
    dbsession = request.dbsession
    mahasiswas = (
        dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()
    )
    return {'mahasiswas': [m.to_dict() for m in mahasiswas]}


@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    """READ ONE: Menampilkan detail mahasiswa berdasarkan ID."""
    dbsession = request.dbsession
    mahasiswa_id = _parse_id(request.matchdict['id'])
    mahasiswa = (
        dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
        if mahasiswa_id is not None
        else None
    )

    if mahasiswa is None:
        return HTTPNotFound(
            json_body={
                'error': (
                    f"Mahasiswa dengan ID {request.matchdict['id']} "
                    'tidak ditemukan'
                )
            }
        )

    return {'mahasiswa': mahasiswa.to_dict()}


@view_config(
    route_name='mahasiswa_add', request_method='POST', renderer='json')
def mahasiswa_add(request):
    """CREATE: Menambahkan data mahasiswa baru dari payload JSON."""
    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(
            json_body={'error': 'Payload harus berupa JSON yang valid'}
        )

    required_fields = ['nim', 'nama', 'jurusan']
    for field in required_fields:
        if not json_data.get(field):
            return HTTPBadRequest(
                json_body={'error': f'Field {field} wajib diisi!'}
            )

    tanggal_lahir = None
    if json_data.get('tanggal_lahir'):
        try:
            tanggal_lahir = datetime.datetime.fromisoformat(
                json_data['tanggal_lahir']
            ).date()
        except (ValueError, TypeError):
            return HTTPBadRequest(
                json_body={
                    'error': (
                        'Format tanggal lahir tidak valid. '
                        'Gunakan format YYYY-MM-DD'
                    )
                }
            )

    mahasiswa = Mahasiswa(
        nim=json_data['nim'],
        nama=json_data['nama'],
        jurusan=json_data['jurusan'],
        tanggal_lahir=tanggal_lahir,
        alamat=json_data.get('alamat'),
    )

    dbsession = request.dbsession
    dbsession.add(mahasiswa)
    try:
        # Flush agar nilai primary key hasil autoincrement langsung terisi.
        dbsession.flush()
    except IntegrityError:
        dbsession.rollback()
        return HTTPBadRequest(
            json_body={
                'error': f"NIM '{json_data['nim']}' sudah digunakan"
            }
        )

    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


@view_config(
    route_name='mahasiswa_update', request_method='PUT', renderer='json')
def mahasiswa_update(request):
    """UPDATE: Memperbarui data mahasiswa yang sudah ada."""
    dbsession = request.dbsession
    mahasiswa_id = _parse_id(request.matchdict['id'])

    mahasiswa = (
        dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
        if mahasiswa_id is not None
        else None
    )
    if mahasiswa is None:
        return HTTPNotFound(
            json_body={
                'error': (
                    f"Mahasiswa dengan ID {request.matchdict['id']} "
                    'tidak ditemukan'
                )
            }
        )

    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(
            json_body={'error': 'Payload harus berupa JSON yang valid'}
        )

    if 'nim' in json_data:
        mahasiswa.nim = json_data['nim']
    if 'nama' in json_data:
        mahasiswa.nama = json_data['nama']
    if 'jurusan' in json_data:
        mahasiswa.jurusan = json_data['jurusan']
    if 'alamat' in json_data:
        mahasiswa.alamat = json_data['alamat']

    if 'tanggal_lahir' in json_data:
        if json_data['tanggal_lahir']:
            try:
                mahasiswa.tanggal_lahir = datetime.datetime.fromisoformat(
                    json_data['tanggal_lahir']
                ).date()
            except (ValueError, TypeError):
                return HTTPBadRequest(
                    json_body={
                        'error': (
                            'Format tanggal lahir tidak valid. '
                            'Gunakan format YYYY-MM-DD'
                        )
                    }
                )
        else:
            mahasiswa.tanggal_lahir = None

    try:
        dbsession.flush()
    except IntegrityError:
        dbsession.rollback()
        return HTTPBadRequest(
            json_body={'error': 'NIM sudah digunakan mahasiswa lain'}
        )

    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


@view_config(
    route_name='mahasiswa_delete', request_method='DELETE', renderer='json')
def mahasiswa_delete(request):
    """DELETE: Menghapus data mahasiswa berdasarkan ID."""
    dbsession = request.dbsession
    mahasiswa_id = _parse_id(request.matchdict['id'])

    mahasiswa = (
        dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
        if mahasiswa_id is not None
        else None
    )
    if mahasiswa is None:
        return HTTPNotFound(
            json_body={
                'error': (
                    f"Mahasiswa dengan ID {request.matchdict['id']} "
                    'tidak ditemukan'
                )
            }
        )

    dbsession.delete(mahasiswa)

    return {
        'success': True,
        'message': (
            f"Mahasiswa dengan ID {request.matchdict['id']} berhasil dihapus"
        ),
    }
