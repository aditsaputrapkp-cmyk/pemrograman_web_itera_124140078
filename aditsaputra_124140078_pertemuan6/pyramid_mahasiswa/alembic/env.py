"""Alembic environment runner untuk aplikasi Pyramid."""
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# Import metadata dan seluruh model agar autogenerate mendeteksi tabel.
from pyramid_mahasiswa.models.meta import Base
import pyramid_mahasiswa.models  # noqa: F401

# Objek config Alembic (nilai dari file .ini).
config = context.config

# Konfigurasi logging dari file .ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata target untuk autogenerate.
target_metadata = Base.metadata


def run_migrations_offline():
    """Menjalankan migrasi dalam mode 'offline' (tanpa koneksi DB)."""
    url = config.get_main_option('sqlalchemy.url')
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={'paramstyle': 'named'},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def _get_section():
    """Mengambil section konfigurasi yang memuat sqlalchemy.url.

    Mendukung dua gaya pemanggilan:
    - `alembic -c development.ini` (url ada di section [app:main])
    - `alembic -c alembic.ini` (url ada di section [alembic])
    """
    section = config.get_section(config.config_ini_section, {})
    if 'sqlalchemy.url' not in section:
        section = config.get_section('app:main', {})
    return section


def run_migrations_online():
    """Menjalankan migrasi dalam mode 'online' (dengan koneksi DB)."""
    connectable = engine_from_config(
        _get_section(),
        prefix='sqlalchemy.',
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
