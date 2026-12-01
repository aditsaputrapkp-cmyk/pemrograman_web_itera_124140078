# Import views to register them with Pyramid
from .category import (  # noqa: F401
    get_categories,
    create_category,
    get_category,
    update_category,
    delete_category,
)
from .product import (  # noqa: F401
    get_products,
    create_product,
    get_product,
    update_product,
    delete_product,
)
