"""Setup script untuk package pyramid_mahasiswa.

Aplikasi RESTful API Manajemen Mahasiswa & Matakuliah berbasis
Pyramid + SQLAlchemy + PostgreSQL.
"""
import os

from setuptools import find_packages, setup

here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'README.md'), encoding='utf-8') as f:
    README = f.read()

requires = [
    'pyramid',
    'pyramid_tm',
    'pyramid_retry',
    'pyramid_jinja2',
    'pyramid_debugtoolbar',
    'SQLAlchemy',
    'transaction',
    'zope.sqlalchemy',
    'waitress',
    'alembic',
    # Driver PostgreSQL.
    # - psycopg2-binary: driver klasik (dipakai pada modul praktikum)
    # - psycopg[binary]: driver v3, dibutuhkan SQLAlchemy 2.x agar URI
    #   `postgresql://...` dapat dibuka tanpa error ModuleNotFoundError.
    'psycopg2-binary',
    'psycopg[binary]',
]

tests_require = [
    'WebTest',
    'pytest',
    'pytest-cov',
]

setup(
    name='pyramid_mahasiswa',
    version='0.0',
    description='RESTful API Manajemen Mahasiswa dan Matakuliah',
    long_description=README,
    long_description_content_type='text/markdown',
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Pyramid',
        'Topic :: Internet :: WWW/HTTP',
    ],
    author='Adit Saputra',
    author_email='aditsaputra@student.itera.ac.id',
    url='https://github.com/',
    keywords='web pyramid pylons',
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    extras_require={
        'testing': tests_require,
    },
    install_requires=requires,
    entry_points={
        'paste.app_factory': [
            'main = pyramid_mahasiswa:main',
        ],
        'console_scripts': [
            'initialize_pyramid_mahasiswa_db = '
            'pyramid_mahasiswa.scripts.initialize_db:main',
        ],
    },
)
