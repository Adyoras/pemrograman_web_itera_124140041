from alembic import op
import sqlalchemy as sa


revision = "20261125_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Membuat tabel mahasiswa."""
    op.create_table(
        "mahasiswa",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nim", sa.Text(), nullable=False, unique=True),
        sa.Column("nama", sa.Text(), nullable=False),
        sa.Column("jurusan", sa.Text(), nullable=False),
        sa.Column("tanggal_lahir", sa.Date(), nullable=True),
        sa.Column("alamat", sa.Text(), nullable=True),
    )


def downgrade():
    """Menghapus tabel mahasiswa."""
    op.drop_table("mahasiswa")
