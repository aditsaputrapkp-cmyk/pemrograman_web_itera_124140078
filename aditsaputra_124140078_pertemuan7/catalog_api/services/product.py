from typing import List, Optional

from ..models.product import Product


class ProductService:
    """Service layer for product business logic."""

    @staticmethod
    def get_all_products(
        dbsession,
        category_id: Optional[int] = None,
        include_inactive: bool = False,
    ) -> List[Product]:
        """Return products, optionally filtered by category."""
        query = dbsession.query(Product)
        if not include_inactive:
            query = query.filter(Product.is_active == True)  # noqa: E712
        if category_id is not None:
            query = query.filter(Product.category_id == category_id)
        return query.order_by(Product.id).all()

    @staticmethod
    def get_product_by_id(dbsession, product_id: int) -> Optional[Product]:
        """Return a product by primary key."""
        return dbsession.get(Product, product_id)

    @staticmethod
    def get_product_by_sku(dbsession, sku: str) -> Optional[Product]:
        """Return a product by its unique SKU."""
        return dbsession.query(Product).filter(Product.sku == sku).first()

    @staticmethod
    def create_product(dbsession, product_data: dict) -> Product:
        """Create a new product."""
        product = Product(**product_data)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def update_product(dbsession, product: Product, update_data: dict) -> Product:
        """Apply partial updates to a product."""
        for field, value in update_data.items():
            setattr(product, field, value)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def delete_product(dbsession, product: Product) -> None:
        """Soft delete a product."""
        product.is_active = False
        dbsession.add(product)
        dbsession.flush()
