from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.orm import relationship

from .base import BaseModel


class Category(BaseModel):
    """Category model (one category has many products)."""
    __tablename__ = 'categories'

    name = Column(String(80), nullable=False, unique=True, index=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # One-to-many: Category -> Product
    products = relationship(
        'Product',
        back_populates='category',
        cascade='all, delete-orphan',
        lazy='select',
    )

    def __repr__(self):
        return f"<Category(name='{self.name}')>"
