"""Setup shell Pyramid (pshell)."""
from pyramid_mahasiswa.models import (
    Mahasiswa,
    Matakuliah,
    get_tm_session,
)


def setup(env):
    """Menyiapkan objek yang tersedia pada sesi pshell interaktif."""
    request = env['request']

    request.tm = env['tm']
    request.dbsession = get_tm_session(
        env['registry']['dbsession_factory'], request.tm)

    env['session'] = request.dbsession
    env['Mahasiswa'] = Mahasiswa
    env['Matakuliah'] = Matakuliah
