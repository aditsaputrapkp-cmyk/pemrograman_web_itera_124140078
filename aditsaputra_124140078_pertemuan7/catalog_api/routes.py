
def includeme(config):
    """Configure routes."""
    config.add_static_view('static', 'static', cache_max_age=3600)

    config.add_route('home', '/')

    # Categories
    config.add_route('api_v1.categories', '/api/v1/categories')
    config.add_route('api_v1.category', r'/api/v1/categories/{id:\d+}')

    # Products
    config.add_route('api_v1.products', '/api/v1/products')
    config.add_route('api_v1.product', r'/api/v1/products/{id:\d+}')
