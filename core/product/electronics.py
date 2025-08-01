from core.product.base_product import BaseProduct

class Electronics(BaseProduct):
    def __init__(self, name: str, price: float, brand: str):
        super().__init__(name, price)
        self.brand = brand

    def get_description(self) -> str:
        return f"Electronics: {self.name} by {self.brand}, price ₹{self.price}"
