from marshmallow import Schema, fields, validate


class KategoriSchema(Schema):
    id = fields.Integer(dump_only=True)
    nama = fields.String(required=True, validate=validate.Length(min=2, max=80))
    deskripsi = fields.String(allow_none=True)
