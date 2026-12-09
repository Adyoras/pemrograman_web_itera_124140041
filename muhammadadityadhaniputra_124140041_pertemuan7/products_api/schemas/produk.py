from marshmallow import Schema, fields, validate


class ProdukSchema(Schema):
    id = fields.Integer(dump_only=True)
    nama = fields.String(required=True, validate=validate.Length(min=2, max=100))
    deskripsi = fields.String(allow_none=True)
    harga = fields.Float(required=True, validate=validate.Range(min=0.01))
    stok = fields.Integer(required=True, validate=validate.Range(min=0))
    kategori_id = fields.Integer(required=True, validate=validate.Range(min=1))
    nama_kategori = fields.String(attribute="kategori.nama", dump_only=True)
