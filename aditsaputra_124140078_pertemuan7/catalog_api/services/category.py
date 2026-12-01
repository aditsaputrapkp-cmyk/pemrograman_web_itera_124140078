from typing import List, Optional

from ..models.category import Category


class CategoryService:
    """Service layer for category business logic."""

    @staticmethod
    def get_all_categories(dbsession, include_inactive: bool = False) -> List[Category]:
        """Return all categories, active only by default."""
        query = dbsession.query(Category)
        if not include_inactive:
            query = query.filter(Category.is_active == True)  # noqa: E712
        return query.order_by(Category.id).all()

    @staticmethod
    def get_category_by_id(dbsession, category_id: int) -> Optional[Category]:
        """Return a category by primary key."""
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_name(dbsession, name: str) -> Optional[Category]:
        """Return a category by its unique name."""
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def create_category(dbsession, category_data: dict) -> Category:
        """Create a new category."""
        category = Category(**category_data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(
        dbsession, category: Category, update_data: dict
    ) -> Category:
        """Apply partial updates to a category."""
        for field, value in update_data.items():
            setattr(category, field, value)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def delete_category(dbsession, category: Category) -> None:
        """Soft delete a category."""
        category.is_active = False
        dbsession.add(category)
        dbsession.flush()
