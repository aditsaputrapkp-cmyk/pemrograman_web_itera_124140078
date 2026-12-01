from marshmallow import ValidationError
from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPConflict,
    HTTPNoContent,
    HTTPNotFound,
)
from pyramid.view import view_config

from ..schemas.product import (
    ProductCreateSchema,
    ProductSchema,
    ProductUpdateSchema,
)
from ..services.category import CategoryService
from ..services.product import ProductService


def _json_body(request):
    try:
        return request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})


@view_config(route_name='api_v1.products', request_method='GET', renderer='json')
def get_products(request):
    """GET /api/v1/products - list active products, optional ?category_id=."""
    category_id = request.GET.get('category_id')
    if category_id is not None:
        try:
            category_id = int(category_id)
        except ValueError:
            raise HTTPBadRequest(
                json={'errors': {'category_id': ['Must be an integer']}}
            )

    products = ProductService.get_all_products(
        request.dbsession, category_id=category_id
    )
    return ProductSchema(many=True).dump(products)


@view_config(route_name='api_v1.products', request_method='POST', renderer='json')
def create_product(request):
    """POST /api/v1/products - create a product."""
    payload = _json_body(request)

    try:
        product_data = ProductCreateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # FK integrity: category must exist and be active
    category = CategoryService.get_category_by_id(
        request.dbsession, product_data['category_id']
    )
    if not category or not category.is_active:
        raise HTTPBadRequest(
            json={'errors': {'category_id': ['Category not found or inactive']}}
        )

    if ProductService.get_product_by_sku(request.dbsession, product_data['sku']):
        raise HTTPConflict(
            json={'errors': {'sku': ['Product with this SKU already exists']}}
        )

    product = ProductService.create_product(request.dbsession, product_data)
    request.response.status = 201
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='GET', renderer='json')
def get_product(request):
    """GET /api/v1/products/{id} - product detail."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound()
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='PUT', renderer='json')
def update_product(request):
    """PUT /api/v1/products/{id} - partial update."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound()

    payload = _json_body(request)
    try:
        update_data = ProductUpdateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    updated = ProductService.update_product(
        request.dbsession, product, update_data
    )
    return ProductSchema().dump(updated)


@view_config(route_name='api_v1.product', request_method='DELETE')
def delete_product(request):
    """DELETE /api/v1/products/{id} - soft delete."""
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound()

    ProductService.delete_product(request.dbsession, product)
    return HTTPNoContent()
