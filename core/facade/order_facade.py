from core.cart.cart import Cart
from core.order.order_builder import OrderBuilder
from core.payment.adapters import RazorpayAdapter
from core.order.order import Order

class OrderPlacementFacade:
    def __init__(self):
        self.cart = Cart()
        self.payment_gateway = RazorpayAdapter()

    def place_order(self, address: str, payment_method: str, coupon: str = "") -> Order:
        if not self.cart.list_products():
            raise Exception("Cart is empty")

        builder = OrderBuilder()
        for product in self.cart.list_products():
            builder.add_product(product)

        builder.set_shipping_address(address)
        builder.set_payment_method(payment_method)

        if coupon:
            builder.apply_coupon(coupon)

        order = builder.build()

        # Simulate payment
        payment_status = self.payment_gateway.pay(order.get_total_price())
        print(" Payment:", payment_status)

        # Clear cart
        self.cart.clear_cart()

        return order
