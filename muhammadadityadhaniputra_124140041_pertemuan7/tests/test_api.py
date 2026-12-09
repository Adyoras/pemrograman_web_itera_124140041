def test_tambah_kategori(app):
    response = app.post_json(
        "/api/v1/kategori",
        {"nama": "Buku", "deskripsi": "Buku dan alat tulis"},
    )

    assert response.status_code == 201
    assert response.json["nama"] == "Buku"


def test_tambah_dan_lihat_produk(app, kategori_id):
    response = app.post_json(
        "/api/v1/produk",
        {
            "nama": "Keyboard",
            "deskripsi": "Keyboard kabel",
            "harga": 150000,
            "stok": 5,
            "kategori_id": kategori_id,
        },
    )

    assert response.status_code == 201
    produk_id = response.json["id"]

    detail = app.get(f"/api/v1/produk/{produk_id}")
    assert detail.status_code == 200
    assert detail.json["nama"] == "Keyboard"
    assert detail.json["nama_kategori"] == "Elektronik"


def test_ubah_hapus_produk(app, kategori_id):
    response = app.post_json(
        "/api/v1/produk",
        {
            "nama": "Mouse",
            "harga": 50000,
            "stok": 3,
            "kategori_id": kategori_id,
        },
    )
    produk_id = response.json["id"]

    updated = app.put_json(
        f"/api/v1/produk/{produk_id}", {"harga": 45000}
    )
    assert updated.json["harga"] == 45000

    deleted = app.delete(f"/api/v1/produk/{produk_id}")
    assert deleted.status_code == 204
    app.get(f"/api/v1/produk/{produk_id}", status=404)


def test_produk_dengan_input_tidak_valid(app, kategori_id):
    response = app.post_json(
        "/api/v1/produk",
        {"nama": "A", "harga": -1, "stok": -2, "kategori_id": kategori_id},
        status=400,
    )

    assert "errors" in response.json
