def includeme(config):
    config.add_route("home", "/")
    config.add_route("kategori_list", "/api/v1/kategori")
    config.add_route("kategori_detail", "/api/v1/kategori/{id}")
    config.add_route("produk_list", "/api/v1/produk")
    config.add_route("produk_detail", "/api/v1/produk/{id}")
