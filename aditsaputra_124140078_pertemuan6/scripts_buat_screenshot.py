"""Membuat tangkapan layar bukti pengujian endpoint API untuk README.

Menjalankan request nyata ke server `pserve` lalu merender halaman HTML
bergaya terminal dan menyimpannya sebagai gambar PNG di folder docs/.

Pemakaian (server harus aktif):

    python scripts_buat_screenshot.py
"""
import json
import os
import urllib.error
import urllib.request

from playwright.sync_api import sync_playwright

BASE_URL = 'http://localhost:6543'
OUT_DIR = os.path.join('docs', 'screenshots')

SKENARIO = [
    ('Mahasiswa', 'GET Semua Mahasiswa', 'GET', '/api/mahasiswa', None),
    ('Mahasiswa', 'GET Detail Mahasiswa ID 1', 'GET', '/api/mahasiswa/1',
     None),
    ('Mahasiswa', 'POST Tambah Mahasiswa', 'POST', '/api/mahasiswa', {
        'nim': '67890',
        'nama': 'Ahmad Fadli',
        'jurusan': 'Teknik Elektro',
        'tanggal_lahir': '2001-11-05',
        'alamat': 'Jl. Mawar No. 10, Surabaya',
    }),
    ('Mahasiswa', 'POST Validasi Gagal (400) Tanpa NIM', 'POST',
     '/api/mahasiswa', {
         'nama': 'Mahasiswa Tanpa NIM',
         'jurusan': 'Informatika',
     }),
    ('Mahasiswa', 'PUT Update Mahasiswa ID 1', 'PUT', '/api/mahasiswa/1', {
        'jurusan': 'Informatika Medis',
        'alamat': 'Jl. Dipati Ukur No. 88, Bandung',
    }),
    ('Mahasiswa', 'DELETE Hapus Mahasiswa ID 3', 'DELETE',
     '/api/mahasiswa/3', None),
    ('Mahasiswa', 'GET 404 Mahasiswa Tidak Ditemukan', 'GET',
     '/api/mahasiswa/3', None),
    ('Matakuliah', 'GET Semua Matakuliah', 'GET', '/api/matakuliah', None),
    ('Matakuliah', 'GET Detail Matakuliah ID 1', 'GET', '/api/matakuliah/1',
     None),
    ('Matakuliah', 'POST Tambah Matakuliah', 'POST', '/api/matakuliah', {
        'kode_mk': 'IF4010',
        'nama_mk': 'Kecerdasan Buatan',
        'sks': 3,
        'semester': 7,
    }),
    ('Matakuliah', 'POST Validasi Gagal (400) Field Kurang', 'POST',
     '/api/matakuliah', {
         'kode_mk': 'IF4020',
         'nama_mk': 'Jaringan Komputer',
     }),
    ('Matakuliah', 'POST Validasi Gagal (400) SKS Nol', 'POST',
     '/api/matakuliah', {
         'kode_mk': 'IF4030',
         'nama_mk': 'Sistem Operasi',
         'sks': 0,
         'semester': 3,
     }),
    ('Matakuliah', 'PUT Update Matakuliah ID 1', 'PUT', '/api/matakuliah/1',
     {
         'nama_mk': 'Pemrograman Web Lanjut',
         'sks': 4,
         'semester': 4,
     }),
    ('Matakuliah', 'DELETE Hapus Matakuliah ID 4', 'DELETE',
     '/api/matakuliah/4', None),
    ('Matakuliah', 'GET 404 Matakuliah Tidak Ditemukan', 'GET',
     '/api/matakuliah/4', None),
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 28px;
    background: #0f172a;
    font-family: 'Cascadia Code', 'Consolas', monospace;
    color: #e2e8f0;
  }}
  .card {{
    background: #1e293b; border-radius: 12px; overflow: hidden;
    box-shadow: 0 20px 50px rgba(0,0,0,.55);
    border: 1px solid #334155;
  }}
  .titlebar {{
    background: #334155; padding: 11px 16px;
    display: flex; align-items: center; gap: 8px;
  }}
  .dot {{ width: 12px; height: 12px; border-radius: 50%; }}
  .r {{ background: #ef4444; }} .y {{ background: #f59e0b; }}
  .g {{ background: #22c55e; }}
  .titlebar span.lbl {{
    margin-left: 12px; font-size: 12px; color: #cbd5e1;
  }}
  .body {{ padding: 20px 22px 24px; }}
  h1 {{ font-size: 15px; margin: 0 0 4px; color: #93c5fd; font-weight: 600; }}
  .sub {{ font-size: 11px; color: #64748b; margin-bottom: 16px; }}
  .label {{
    font-size: 10px; text-transform: uppercase; letter-spacing: .09em;
    color: #64748b; margin: 14px 0 6px;
  }}
  pre {{
    margin: 0; padding: 12px 14px; background: #020617;
    border-radius: 8px; border-left: 3px solid #3b82f6;
    font-size: 12.5px; line-height: 1.55; white-space: pre-wrap;
    word-break: break-word; color: #dbeafe;
  }}
  .cmd {{ border-left-color: #a855f7; color: #e9d5ff; }}
  .status {{
    display: inline-block; padding: 4px 12px; border-radius: 6px;
    font-size: 12px; font-weight: 700; margin-bottom: 2px;
  }}
  .ok {{ background: #14532d; color: #86efac; }}
  .err {{ background: #7f1d1d; color: #fca5a5; }}
  .warn {{ background: #78350f; color: #fcd34d; }}
  .foot {{
    margin-top: 16px; padding-top: 12px; border-top: 1px solid #334155;
    font-size: 10.5px; color: #64748b;
  }}
</style>
</head>
<body>
<div class="card">
  <div class="titlebar">
    <div class="dot r"></div><div class="dot y"></div><div class="dot g"></div>
    <span class="lbl">{title} &mdash; Pyramid REST API Testing</span>
  </div>
  <div class="body">
    <h1>{title}</h1>
    <div class="sub">Modul: {module} &nbsp;|&nbsp; Base URL: {base_url}</div>

    <div class="label">Perintah cURL</div>
    <pre class="cmd">{curl}</pre>

    <div class="label">HTTP Status Code</div>
    <div class="status {status_class}">{status}</div>

    <div class="label">Response Body</div>
    <pre>{body}</pre>

    <div class="foot">
      Adit Saputra &middot; 124140078 &middot; Kelas RA &middot;
      Praktikum Pemrograman Aplikasi Web &middot; Pertemuan 6
    </div>
  </div>
</div>
</body>
</html>
"""


def buat_curl(method, path, payload):
    """Menyusun teks perintah cURL."""
    if payload is None:
        return f'curl -X {method} {BASE_URL}{path}'
    body = json.dumps(payload)
    return (
        f'curl -X {method} {BASE_URL}{path} \\\n'
        f'  -H "Content-Type: application/json" \\\n'
        f"  -d '{body}'"
    )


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


def kelas_status(status):
    """Menentukan warna badge berdasarkan status code."""
    if 200 <= status < 300:
        return 'ok'
    if status == 404:
        return 'warn'
    return 'err'


def main():
    """Menjalankan seluruh skenario dan menyimpan screenshot."""
    os.makedirs(OUT_DIR, exist_ok=True)
    hasil = []

    for idx, (module, judul, method, path, payload) in enumerate(
            SKENARIO, start=1):
        status, body = kirim(method, path, payload)
        try:
            body_pretty = json.dumps(json.loads(body), indent=2)
        except (ValueError, TypeError):
            body_pretty = body

        html = HTML_TEMPLATE.format(
            title=f'{idx:02d}. {judul}',
            module=module,
            base_url=BASE_URL,
            curl=buat_curl(method, path, payload)
            .replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'),
            status=f'HTTP {status}',
            status_class=kelas_status(status),
            body=body_pretty.replace('&', '&amp;')
            .replace('<', '&lt;').replace('>', '&gt;'),
        )

        slug = judul.lower()
        for ch in ['(', ')', '/', ' ', ',']:
            slug = slug.replace(ch, '_')
        slug = slug.replace('__', '_').strip('_')
        nama_file = f'{idx:02d}_{module.lower()}_{slug}.png'
        hasil.append((nama_file, html, module))

    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='msedge')
        page = browser.new_page(viewport={'width': 900, 'height': 760},
                                device_scale_factor=2)
        for nama_file, html, _ in hasil:
            page.set_content(html, wait_until='load')
            page.screenshot(
                path=os.path.join(OUT_DIR, nama_file), full_page=True)
            print('tersimpan:', nama_file)
        browser.close()

    print(f'\nSelesai. {len(hasil)} screenshot di folder {OUT_DIR}')


if __name__ == '__main__':
    main()
