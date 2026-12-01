from marshmallow import Schema, fields, validate

from .category import CategoryNestedSchema


class ProductSchema(Schema):
    """Full product schema (serialization + validation)."""
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    sku = fields.String(required=True, validate=validate.Length(min=5, max=50))
    stock = fields.Float(validate=validate.Range(min=0))
    is_active = fields.Boolean()
    category_id = fields.Integer(required=True)
    category = fields.Nested(CategoryNestedSchema, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class ProductCreateSchema(ProductSchema):
    """Schema for product creation."""
    pass


class ProductUpdateSchema(Schema):
    """Schema for partial product updates (sku & category_id are immutable)."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Float(validate=validate.Range(min=0))
    is_active = fields.Boolean()
