"""Buat tabel kategori dan produk.

Revision ID: 20261209_01
Revises:
Create Date: 2026-12-09
"""
from alembic import op
import sqlalchemy as sa


revision = "20261209_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nama", sa.String(length=80), nullable=False, unique=True),
        sa.Column("deskripsi", sa.Text(), nullable=True),
    )
    op.create_table(
        "produk",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nama", sa.String(length=100), nullable=False),
        sa.Column("deskripsi", sa.Text(), nullable=True),
        sa.Column("harga", sa.Numeric(10, 2), nullable=False),
        sa.Column("stok", sa.Integer(), nullable=False),
        sa.Column("kategori_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["kategori_id"], ["kategori.id"]),
    )


def downgrade():
    op.drop_table("produk")
    op.drop_table("kategori")
