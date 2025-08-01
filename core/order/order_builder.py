from core.order.order import Order
from core.product.base_product import BaseProduct

class OrderBuilder:
    def __init__(self):
        self.order = Order()

    def add_product(self, product: BaseProduct):
        self.order.products.append(product)
        return self

    def apply_coupon(self, coupon: str):
        self.order.coupon = coupon
        return self

    def set_payment_method(self, payment_method: str):
        self.order.payment_method = payment_method
        return self

    def set_delivery_instructions(self, instructions: str):
        self.order.delivery_instructions = instructions
        return self

    def set_shipping_address(self, address: str):
        self.order.shipping_address = address
        return self

    def build(self) -> Order:
        return self.order
