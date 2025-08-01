from core.product.base_product import BaseProduct

# Base Decorator
class ProductDecorator(BaseProduct):
    def __init__(self, base_product: BaseProduct):
        super().__init__(base_product.name, base_product.price)
        self.base_product = base_product

    def get_description(self) -> str:
        return self.base_product.get_description()

    def get_price(self) -> float:
        return self.base_product.get_price()

# Concrete Decorators
class GiftWrap(ProductDecorator):
    def get_description(self) -> str:
        return self.base_product.get_description() + " + Gift Wrap"

    def get_price(self) -> float:
        return self.base_product.get_price() + 50.0

class ExpressDelivery(ProductDecorator):
    def get_description(self) -> str:
        return self.base_product.get_description() + " + Express Delivery"

    def get_price(self) -> float:
        return self.base_product.get_price() + 100.0

class ExtendedWarranty(ProductDecorator):
    def get_description(self) -> str:
        return self.base_product.get_description() + " + 2-Year Warranty"

    def get_price(self) -> float:
        return self.base_product.get_price() + 2000.0
