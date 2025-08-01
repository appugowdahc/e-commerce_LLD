from typing import List
from core.product.base_product import BaseProduct

class Order:
    def __init__(self):
        self.products: List[BaseProduct] = []
        self.coupon: str = ""
        self.payment_method: str = ""
        self.delivery_instructions: str = ""
        self.shipping_address: str = ""

    def get_total_price(self) -> float:
        return sum(product.get_price() for product in self.products)

    def __str__(self):
        product_list = "\n  ".join([p.get_description() for p in self.products])
        return (
            f"Order Summary:\n"
            f"  Products:\n  {product_list}\n"
            f"  Coupon: {self.coupon}\n"
            f"  Payment: {self.payment_method}\n"
            f"  Delivery Instructions: {self.delivery_instructions}\n"
            f"  Address: {self.shipping_address}\n"
            f"  Total: ₹{self.get_total_price()}\n"
        )
