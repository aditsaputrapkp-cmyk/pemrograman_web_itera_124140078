from marshmallow import ValidationError
from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPConflict,
    HTTPNoContent,
    HTTPNotFound,
)
from pyramid.view import view_config

from ..schemas.category import (
    CategoryCreateSchema,
    CategorySchema,
    CategoryUpdateSchema,
)
from ..services.category import CategoryService


def _json_body(request):
    try:
        return request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    """GET /api/v1/categories - list active categories."""
    categories = CategoryService.get_all_categories(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    """POST /api/v1/categories - create a category."""
    payload = _json_body(request)

    try:
        category_data = CategoryCreateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if CategoryService.get_category_by_name(request.dbsession, category_data['name']):
        raise HTTPConflict(
            json={'errors': {'name': ['Category with this name already exists']}}
        )

    category = CategoryService.create_category(request.dbsession, category_data)
    request.response.status = 201
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    """GET /api/v1/categories/{id} - category detail."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPNotFound()
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    """PUT /api/v1/categories/{id} - partial update."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPNotFound()

    payload = _json_body(request)
    try:
        update_data = CategoryUpdateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    new_name = update_data.get('name')
    if new_name and new_name != category.name:
        if CategoryService.get_category_by_name(request.dbsession, new_name):
            raise HTTPConflict(
                json={'errors': {'name': ['Category with this name already exists']}}
            )

    updated = CategoryService.update_category(
        request.dbsession, category, update_data
    )
    return CategorySchema().dump(updated)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    """DELETE /api/v1/categories/{id} - soft delete."""
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPNotFound()

    CategoryService.delete_category(request.dbsession, category)
    return HTTPNoContent()
