"""View controller CRUD untuk data matakuliah."""
from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
)
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Matakuliah

# Field wajib pada payload matakuliah.
REQUIRED_FIELDS = ['kode_mk', 'nama_mk', 'sks', 'semester']


def _parse_id(raw_id):
    """Mengubah ID dari URL (string) menjadi integer.

    Mengembalikan None bila ID bukan bilangan bulat yang valid.
    """
    try:
        return int(raw_id)
    except (TypeError, ValueError):
        return None


def _parse_positive_int(value):
    """Mengubah nilai menjadi integer positif (> 0).

    Mengembalikan None bila nilai bukan bilangan bulat positif.
    """
    try:
        # bool adalah subclass int, tolak secara eksplisit.
        if isinstance(value, bool):
            return None
        number = int(value)
    except (TypeError, ValueError):
        return None
    if number <= 0:
        return None
    return number


@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """READ ALL: Menampilkan seluruh daftar mata kuliah."""
    dbsession = request.dbsession
    matakuliahs = (
        dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
    )
    return {'matakuliahs': [mk.to_dict() for mk in matakuliahs]}


@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """READ ONE: Menampilkan detail mata kuliah berdasarkan ID."""
    dbsession = request.dbsession
    matakuliah_id = _parse_id(request.matchdict['id'])
    matakuliah = (
        dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
        if matakuliah_id is not None
        else None
    )

    if matakuliah is None:
        return HTTPNotFound(
            json_body={
                'error': (
                    f"Matakuliah dengan ID {request.matchdict['id']} "
                    'tidak ditemukan'
                )
            }
        )

    return {'matakuliah': matakuliah.to_dict()}


@view_config(
    route_name='matakuliah_add', request_method='POST', renderer='json')
def matakuliah_add(request):
    """CREATE: Menambahkan data mata kuliah baru."""
    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(
            json_body={'error': 'Payload harus berupa JSON yang valid'}
        )

    # Validasi field wajib.
    for field in REQUIRED_FIELDS:
        if json_data.get(field) in (None, ''):
            return HTTPBadRequest(
                json_body={'error': f'Field {field} wajib diisi!'}
            )

    # Validasi sks dan semester harus integer positif.
    sks = _parse_positive_int(json_data['sks'])
    if sks is None:
        return HTTPBadRequest(
            json_body={
                'error': 'Field sks harus berupa bilangan bulat positif (> 0)'
            }
        )

    semester = _parse_positive_int(json_data['semester'])
    if semester is None:
        return HTTPBadRequest(
            json_body={
                'error': (
                    'Field semester harus berupa bilangan bulat positif (> 0)'
                )
            }
        )

    matakuliah = Matakuliah(
        kode_mk=json_data['kode_mk'],
        nama_mk=json_data['nama_mk'],
        sks=sks,
        semester=semester,
    )

    dbsession = request.dbsession
    dbsession.add(matakuliah)
    try:
        # Flush agar nilai primary key hasil autoincrement langsung terisi.
        dbsession.flush()
    except IntegrityError:
        dbsession.rollback()
        return HTTPBadRequest(
            json_body={
                'error': (
                    f"Kode mata kuliah '{json_data['kode_mk']}' "
                    'sudah digunakan'
                )
            }
        )

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(
    route_name='matakuliah_update', request_method='PUT', renderer='json')
def matakuliah_update(request):
    """UPDATE: Memperbarui data mata kuliah yang sudah ada."""
    dbsession = request.dbsession
    matakuliah_id = _parse_id(request.matchdict['id'])

    matakuliah = (
        dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
        if matakuliah_id is not None
        else None
    )
    if matakuliah is None:
        return HTTPNotFound(
            json_body={
                'error': (
                    f"Matakuliah dengan ID {request.matchdict['id']} "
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

    if 'kode_mk' in json_data:
        if not json_data['kode_mk']:
            return HTTPBadRequest(
                json_body={'error': 'Field kode_mk tidak boleh kosong!'}
            )
        matakuliah.kode_mk = json_data['kode_mk']

    if 'nama_mk' in json_data:
        if not json_data['nama_mk']:
            return HTTPBadRequest(
                json_body={'error': 'Field nama_mk tidak boleh kosong!'}
            )
        matakuliah.nama_mk = json_data['nama_mk']

    if 'sks' in json_data:
        sks = _parse_positive_int(json_data['sks'])
        if sks is None:
            return HTTPBadRequest(
                json_body={
                    'error': (
                        'Field sks harus berupa bilangan bulat positif (> 0)'
                    )
                }
            )
        matakuliah.sks = sks

    if 'semester' in json_data:
        semester = _parse_positive_int(json_data['semester'])
        if semester is None:
            return HTTPBadRequest(
                json_body={
                    'error': (
                        'Field semester harus berupa bilangan bulat '
                        'positif (> 0)'
                    )
                }
            )
        matakuliah.semester = semester

    try:
        dbsession.flush()
    except IntegrityError:
        dbsession.rollback()
        return HTTPBadRequest(
            json_body={'error': 'Kode mata kuliah sudah digunakan'}
        )

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(
    route_name='matakuliah_delete', request_method='DELETE', renderer='json')
def matakuliah_delete(request):
    """DELETE: Menghapus data mata kuliah berdasarkan ID."""
    dbsession = request.dbsession
    matakuliah_id = _parse_id(request.matchdict['id'])

    matakuliah = (
        dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
        if matakuliah_id is not None
        else None
    )
    if matakuliah is None:
        return HTTPNotFound(
            json_body={
                'error': (
                    f"Matakuliah dengan ID {request.matchdict['id']} "
                    'tidak ditemukan'
                )
            }
        )

    dbsession.delete(matakuliah)

    return {
        'success': True,
        'message': (
            f"Matakuliah dengan ID {request.matchdict['id']} berhasil dihapus"
        ),
    }
