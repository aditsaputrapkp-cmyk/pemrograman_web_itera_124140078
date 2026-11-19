"""View default untuk halaman beranda API."""
from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home(request):
    """Menampilkan informasi singkat endpoint yang tersedia."""
    return {
        'application': 'RESTful API Manajemen Mahasiswa & Matakuliah',
        'author': 'Adit Saputra (124140078)',
        'endpoints': {
            'mahasiswa': [
                'GET    /api/mahasiswa',
                'GET    /api/mahasiswa/{id}',
                'POST   /api/mahasiswa',
                'PUT    /api/mahasiswa/{id}',
                'DELETE /api/mahasiswa/{id}',
            ],
            'matakuliah': [
                'GET    /api/matakuliah',
                'GET    /api/matakuliah/{id}',
                'POST   /api/matakuliah',
                'PUT    /api/matakuliah/{id}',
                'DELETE /api/matakuliah/{id}',
            ],
        },
    }
