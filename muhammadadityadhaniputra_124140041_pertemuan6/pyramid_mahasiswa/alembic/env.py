from alembic import context
from sqlalchemy import engine_from_config, pool

from pyramid_mahasiswa.models import Base, Mahasiswa, Matakuliah


config = context.config
settings = config.get_section("app:main")
config.set_main_option("sqlalchemy.url", settings["sqlalchemy.url"])
target_metadata = Base.metadata


def run_migrations_offline():
    """Menjalankan migrasi tanpa membuka koneksi database."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Menjalankan migrasi dengan koneksi database."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
