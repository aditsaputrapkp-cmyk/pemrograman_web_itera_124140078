from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    """Full category schema (serialization + validation)."""
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=80))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class CategoryCreateSchema(CategorySchema):
    """Schema for category creation."""
    pass


class CategoryUpdateSchema(Schema):
    """Schema for partial category updates."""
    name = fields.String(validate=validate.Length(min=2, max=80))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()


class CategoryNestedSchema(Schema):
    """Minimal category representation used inside product responses."""
    id = fields.Integer(dump_only=True)
    name = fields.String(dump_only=True)
