from alembic import op
import sqlalchemy as sa


revision = "20261125_02"
down_revision = "20261125_01"
branch_labels = None
depends_on = None


def upgrade():
    """Membuat tabel matakuliah."""
    op.create_table(
        "matakuliah",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("kode_mk", sa.Text(), nullable=False, unique=True),
        sa.Column("nama_mk", sa.Text(), nullable=False),
        sa.Column("sks", sa.Integer(), nullable=False),
        sa.Column("semester", sa.Integer(), nullable=False),
    )


def downgrade():
    """Menghapus tabel matakuliah."""
    op.drop_table("matakuliah")
