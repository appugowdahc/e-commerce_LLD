from core.product.base_product import BaseProduct

class Clothing(BaseProduct):
    def __init__(self, name: str, price: float, size: str):
        super().__init__(name, price)
        self.size = size

    def get_description(self) -> str:
        return f"Clothing: {self.name} size {self.size}, price ₹{self.price}"
