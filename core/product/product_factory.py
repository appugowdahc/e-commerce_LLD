from core.product.electronics import Electronics
from core.product.clothing import Clothing
from core.product.base_product import BaseProduct

class ProductFactory:
    @staticmethod
    def create_product(product_type: str, **kwargs) -> BaseProduct:
        if product_type == "electronics":
            return Electronics(kwargs['name'], kwargs['price'], kwargs['brand'])
        elif product_type == "clothing":
            return Clothing(kwargs['name'], kwargs['price'], kwargs['size'])
        else:
            raise ValueError(f"Unknown product type: {product_type}")
