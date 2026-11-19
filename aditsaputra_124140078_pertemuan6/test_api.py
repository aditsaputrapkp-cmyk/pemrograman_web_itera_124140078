"""Skrip pengujian otomatis seluruh endpoint REST API (Mahasiswa & Matakuliah).

Jalankan setelah server `pserve development.ini` aktif:

    python test_api.py

Skrip ini mencetak perintah cURL beserta status code dan body respons
sehingga keluarannya dapat dijadikan bukti pengujian pada README.
"""
import json
import urllib.error
import urllib.request

BASE_URL = 'http://localhost:6543'

# Daftar skenario: (judul, method, path, payload)
SKENARIO = [
    # ---------- MAHASISWA ----------
    ('1. READ ALL - GET /api/mahasiswa', 'GET', '/api/mahasiswa', None),
    ('2. READ ONE - GET /api/mahasiswa/1', 'GET', '/api/mahasiswa/1', None),
    ('3. CREATE - POST /api/mahasiswa', 'POST', '/api/mahasiswa', {
        'nim': '67890',
        'nama': 'Ahmad Fadli',
        'jurusan': 'Teknik Elektro',
        'tanggal_lahir': '2001-11-05',
        'alamat': 'Jl. Mawar No. 10, Surabaya',
    }),
    ('4. VALIDASI 400 - POST /api/mahasiswa (tanpa nim)', 'POST',
     '/api/mahasiswa', {
         'nama': 'Mahasiswa Tanpa NIM',
         'jurusan': 'Informatika',
     }),
    ('5. UPDATE - PUT /api/mahasiswa/1', 'PUT', '/api/mahasiswa/1', {
        'jurusan': 'Informatika Medis',
        'alamat': 'Jl. Dipati Ukur No. 88, Bandung',
    }),
    ('6. DELETE - DELETE /api/mahasiswa/3', 'DELETE', '/api/mahasiswa/3',
     None),
    ('7. NOT FOUND 404 - GET /api/mahasiswa/3', 'GET', '/api/mahasiswa/3',
     None),
    # ---------- MATAKULIAH ----------
    ('8. READ ALL - GET /api/matakuliah', 'GET', '/api/matakuliah', None),
    ('9. READ ONE - GET /api/matakuliah/1', 'GET', '/api/matakuliah/1',
     None),
    ('10. CREATE - POST /api/matakuliah', 'POST', '/api/matakuliah', {
        'kode_mk': 'IF4010',
        'nama_mk': 'Kecerdasan Buatan',
        'sks': 3,
        'semester': 7,
    }),
    ('11. VALIDASI 400 - POST /api/matakuliah (field tidak lengkap)', 'POST',
     '/api/matakuliah', {
         'kode_mk': 'IF4020',
         'nama_mk': 'Jaringan Komputer',
     }),
    ('12. VALIDASI 400 - POST /api/matakuliah (sks = 0)', 'POST',
     '/api/matakuliah', {
         'kode_mk': 'IF4030',
         'nama_mk': 'Sistem Operasi',
         'sks': 0,
         'semester': 3,
     }),
    ('13. VALIDASI 400 - POST /api/matakuliah (semester negatif)', 'POST',
     '/api/matakuliah', {
         'kode_mk': 'IF4040',
         'nama_mk': 'Multimedia',
         'sks': 3,
         'semester': -2,
     }),
    ('14. UPDATE - PUT /api/matakuliah/1', 'PUT', '/api/matakuliah/1', {
        'nama_mk': 'Pemrograman Web Lanjut',
        'sks': 4,
        'semester': 4,
    }),
    ('15. DELETE - DELETE /api/matakuliah/4', 'DELETE', '/api/matakuliah/4',
     None),
    ('16. NOT FOUND 404 - GET /api/matakuliah/4', 'GET', '/api/matakuliah/4',
     None),
]


def cetak_curl(method, path, payload):
    """Mencetak perintah cURL yang setara dengan request."""
    if payload is None:
        print(f'curl -X {method} {BASE_URL}{path}')
        return
    body = json.dumps(payload)
    print(f'curl -X {method} {BASE_URL}{path} \\')
    print('  -H "Content-Type: application/json" \\')
    print(f"  -d '{body}'")


def kirim(method, path, payload):
    """Mengirim request HTTP dan mengembalikan (status, body)."""
    data = json.dumps(payload).encode('utf-8') if payload is not None else None
    req = urllib.request.Request(
        f'{BASE_URL}{path}', data=data, method=method,
        headers={'Content-Type': 'application/json'},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status, resp.read().decode('utf-8')
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode('utf-8')


def main():
    """Menjalankan seluruh skenario pengujian."""
    lulus = 0
    for judul, method, path, payload in SKENARIO:
        print('=' * 70)
        print(judul)
        print('-' * 70)
        cetak_curl(method, path, payload)
        print('-' * 70)
        status, body = kirim(method, path, payload)
        try:
            body_pretty = json.dumps(json.loads(body), indent=2)
        except (ValueError, TypeError):
            body_pretty = body
        print(f'HTTP {status}')
        print(body_pretty)
        print()
        if status < 400:
            lulus += 1

    print('=' * 70)
    print(f'Ringkasan: {lulus}/{len(SKENARIO)} request sukses (2xx)')
    print('=' * 70)


if __name__ == '__main__':
    main()
