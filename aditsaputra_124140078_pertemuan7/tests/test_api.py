"""Unit tests for Category and Product REST API endpoints."""


def _create_category(testapp, name='Elektronik', description='Gadget'):
    response = testapp.post_json(
        '/api/v1/categories',
        {'name': name, 'description': description},
    )
    return response


def test_category_model(dbsession):
    """Category model stores data and generates id/created_at."""
    from catalog_api.models.category import Category

    category = Category(name='Test Category')
    dbsession.add(category)
    dbsession.flush()

    assert category.id is not None
    assert category.created_at is not None
    assert category.is_active is True


def test_product_model(dbsession):
    """Product model stores data and generates id/created_at."""
    from catalog_api.models.category import Category
    from catalog_api.models.product import Product

    category = Category(name='Model Cat')
    dbsession.add(category)
    dbsession.flush()

    product = Product(
        name='Test Product',
        price=10.99,
        sku='TEST123',
        category_id=category.id,
    )
    dbsession.add(product)
    dbsession.flush()

    assert product.id is not None
    assert product.created_at is not None
    assert product.is_active is True
    assert product.category.name == 'Model Cat'


def test_create_category_endpoint(testapp):
    """POST /api/v1/categories returns 201 and the new category."""
    response = _create_category(testapp, name='Kategori Baru')
    assert response.status_code == 201
    body = response.json
    assert body['name'] == 'Kategori Baru'
    assert body['id'] is not None
    assert body['is_active'] is True


def test_list_categories_endpoint(testapp):
    """GET /api/v1/categories returns a JSON list."""
    _create_category(testapp, name='Kategori List')
    response = testapp.get('/api/v1/categories')
    assert response.status_code == 200
    assert isinstance(response.json, list)
    names = [item['name'] for item in response.json]
    assert 'Kategori List' in names


def test_create_product_endpoint(testapp):
    """POST /api/v1/products returns 201 with nested category."""
    category = _create_category(testapp, name='Kategori Produk').json
    response = testapp.post_json(
        '/api/v1/products',
        {
            'name': 'Produk Baru',
            'description': 'Deskripsi',
            'price': 150.5,
            'sku': 'PRD001',
            'stock': 7,
            'category_id': category['id'],
        },
    )
    assert response.status_code == 201
    body = response.json
    assert body['name'] == 'Produk Baru'
    assert body['category']['id'] == category['id']
    assert body['stock'] == 7


def test_create_product_invalid_category(testapp):
    """POST /api/v1/products with unknown category returns 400."""
    response = testapp.post_json(
        '/api/v1/products',
        {
            'name': 'Produk Tanpa Kategori',
            'price': 10,
            'sku': 'PRD999',
            'category_id': 99999,
        },
        expect_errors=True,
    )
    assert response.status_code == 400
    assert 'category_id' in response.json['errors']


def test_create_product_duplicate_sku(testapp):
    """POST /api/v1/products with duplicate SKU returns 409."""
    category = _create_category(testapp, name='Kategori Dup').json
    payload = {
        'name': 'Produk Dup',
        'price': 20,
        'sku': 'DUP001',
        'category_id': category['id'],
    }
    first = testapp.post_json('/api/v1/products', payload)
    assert first.status_code == 201

    second = testapp.post_json('/api/v1/products', payload, expect_errors=True)
    assert second.status_code == 409
    assert 'sku' in second.json['errors']


def test_update_product_endpoint(testapp):
    """PUT /api/v1/products/{id} updates only provided fields."""
    category = _create_category(testapp, name='Kategori Update').json
    created = testapp.post_json(
        '/api/v1/products',
        {
            'name': 'Produk Awal',
            'price': 100,
            'sku': 'UPD001',
            'category_id': category['id'],
        },
    ).json

    response = testapp.put_json(
        f"/api/v1/products/{created['id']}",
        {'name': 'Produk Diubah', 'price': 125.5},
    )
    assert response.status_code == 200
    body = response.json
    assert body['name'] == 'Produk Diubah'
    assert body['price'] == 125.5
    assert body['sku'] == 'UPD001'


def test_delete_product_endpoint(testapp):
    """DELETE /api/v1/products/{id} soft deletes (204 then 404)."""
    category = _create_category(testapp, name='Kategori Hapus').json
    created = testapp.post_json(
        '/api/v1/products',
        {
            'name': 'Produk Hapus',
            'price': 50,
            'sku': 'DEL001',
            'category_id': category['id'],
        },
    ).json

    delete = testapp.delete(f"/api/v1/products/{created['id']}")
    assert delete.status_code == 204

    detail = testapp.get(f"/api/v1/products/{created['id']}", expect_errors=True)
    assert detail.status_code == 404
