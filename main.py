from core.product.product_factory import ProductFactory
from core.cart.cart import Cart
from core.order.order_builder import OrderBuilder


if __name__ == "__main__":
    laptop = ProductFactory.create_product(
        "electronics",
        name="Laptop",
        price=75000.0,
        brand="Dell"
    )

    tshirt = ProductFactory.create_product(
        "clothing",
        name="T-Shirt",
        price=999.0,
        size="M"
    )

    print(laptop.get_description())   # Electronics: Laptop by Dell, price ₹75000.0
    print(tshirt.get_description())   # Clothing: T-Shirt size M, price ₹999.0
    



if __name__ == "__main__":
    laptop = ProductFactory.create_product(
        "electronics",
        name="Laptop",
        price=75000.0,
        brand="Dell"
    )

    tshirt = ProductFactory.create_product(
        "clothing",
        name="T-Shirt",
        price=999.0,
        size="M"
    )

    order = (
        OrderBuilder()
        .add_product(laptop)
        .add_product(tshirt)
        .apply_coupon("SUMMER10")
        .set_payment_method("Credit Card")
        .set_delivery_instructions("Leave at the front door")
        .set_shipping_address("123, Tech Park, Bangalore")
        .build()
    )

    print(order)


if __name__ == "__main__":
    # Create Products
    laptop = ProductFactory.create_product("electronics", name="Laptop", price=75000.0, brand="Dell")
    tshirt = ProductFactory.create_product("clothing", name="T-Shirt", price=999.0, size="M")

    # Add to Singleton Cart
    cart1 = Cart()
    cart2 = Cart()

    cart1.add_product(laptop)
    cart2.add_product(tshirt)  # cart2 is same as cart1 due to singleton

    print(" Cart Products:")
    for product in cart1.list_products():
        print("-", product.get_description())

    print("Total in cart:", cart1.total_price())  # Should show sum of both items

    # Convert cart to order using Builder
    builder = OrderBuilder()
    for p in cart1.list_products():
        builder.add_product(p)

    order = builder.set_payment_method("Credit Card") \
                   .set_shipping_address("123, Tech Park") \
                   .build()

    print("\n Final Order:")
    print(order)


##prototype pattern
if __name__ == "__main__":
    # Base product
    base_laptop = ProductFactory.create_product(
        "electronics", name="Base Laptop", price=60000.0, brand="Dell"
    )

    # Clone and customize
    gaming_laptop = base_laptop.clone()
    gaming_laptop.name = "Gaming Laptop"
    gaming_laptop.price = 85000.0
    gaming_laptop.brand = "Dell G-Series"

    # Create clothing item
    tshirt = ProductFactory.create_product(
        "clothing", name="T-Shirt", price=999.0, size="M"
    )

    # Add to cart
    cart = Cart()
    cart.clear_cart()
    cart.add_product(gaming_laptop)
    cart.add_product(tshirt)

    # Convert to order
    order = (
        OrderBuilder()
        .add_product(gaming_laptop)
        .add_product(tshirt)
        .apply_coupon("GAMER10")
        .set_payment_method("UPI")
        .set_shipping_address("Gamer's Den, Bangalore")
        .build()
    )

    print(" Order with Prototype Product:")
    print(order)


##test absract ui factory design pattern

from core.ui.mobile_ui_factory import MobileUIFactory
from core.ui.desktop_ui_factory import DesktopUIFactory

def render_ui(factory):
    button = factory.create_button()
    image = factory.create_image()
    text = factory.create_text()
    print(button.render())
    print(image.render())
    print(text.render())

if __name__ == "__main__":
    print(" Mobile UI:")
    render_ui(MobileUIFactory())

    print("\n Desktop UI:")
    render_ui(DesktopUIFactory())

##adapter design pattern
from core.payment.adapters import RazorpayAdapter, PayPalAdapter

if __name__ == "__main__":
    print(" Payments via Adapters:\n")

    razorpay = RazorpayAdapter()
    print(razorpay.pay(1999.00))  # ₹1999.00 via Razorpay

    paypal = PayPalAdapter()
    print(paypal.pay(1999.00))    # ₹1999.00 via PayPal (converted to USD)

## decorator design pattern
from core.product.product_factory import ProductFactory
from core.product.decorators import GiftWrap, ExpressDelivery, ExtendedWarranty

if __name__ == "__main__":
    print(" Product with Add-ons:\n")

    laptop = ProductFactory.create_product("electronics", name="MacBook Air", price=95000.0, brand="Apple")

    # Apply decorators
    laptop_with_wrap = GiftWrap(laptop)
    laptop_with_express = ExpressDelivery(laptop_with_wrap)
    final_laptop = ExtendedWarranty(laptop_with_express)

    print(final_laptop.get_description())
    print(f"Total Price: ₹{final_laptop.get_price()}")

## facade design pattern
from core.product.product_factory import ProductFactory
from core.cart.cart import Cart
from core.facade.order_facade import OrderPlacementFacade

if __name__ == "__main__":
    print(" Placing Order with Facade:\n")

    # Add products to cart
    cart = Cart()
    cart.clear_cart()
    laptop = ProductFactory.create_product("electronics", name="MacBook Air", price=95000.0, brand="Apple")
    tshirt = ProductFactory.create_product("clothing", name="T-Shirt", price=999.0, size="L")
    cart.add_product(laptop)
    cart.add_product(tshirt)

    # Use facade to place order
    facade = OrderPlacementFacade()
    order = facade.place_order("742 Evergreen Terrace, Springfield", "UPI", coupon="DIWALI50")

    print("\n Final Order:")
    print(order)

##proxy pattern
from core.product.proxy_reviews import ProductReviewsProxy

if __name__ == "__main__":
    print(" Using Proxy for Lazy Review Loading:\n")

    proxy = ProductReviewsProxy(product_id=101)

    print(" Reviews are not loaded yet...")

    input("\nPress Enter to view reviews...\n")

    reviews = proxy.get_reviews()
    for review in reviews:
        print( review)

## strategy pattern
from core.strategy.discount_strategy import FlatDiscount, PercentageDiscount, NoDiscount
from core.strategy.discount_context import DiscountContext

if __name__ == "__main__":
    print(" Applying Different Discount Strategies:\n")

    total_price = 5000.0

    context = DiscountContext(NoDiscount())
    print(f"No Discount: ₹{context.calculate_price(total_price)}")

    context.set_strategy(FlatDiscount(1000))
    print(f"Flat ₹1000 Off: ₹{context.calculate_price(total_price)}")

    context.set_strategy(PercentageDiscount(20))
    print(f"20% Off: ₹{context.calculate_price(total_price)}")

## observer patter
from core.observer.order_subject import Order
from core.observer.order_observers import EmailService, SMSService, InventoryService

if __name__ == "__main__":
    print("\n Observer Pattern Example - Order Status Notifications\n")

    order = Order(order_id=2024)

    email = EmailService()
    sms = SMSService()
    inventory = InventoryService()

    order.attach(email)
    order.attach(sms)
    order.attach(inventory)

    order.update_status("PLACED")
    order.update_status("SHIPPED")
    order.update_status("DELIVERED")

###state pattern

from core.state.order_context import OrderContext

if __name__ == "__main__":
    print("\n State Pattern Example - Order Lifecycle\n")

    order = OrderContext()

    order.proceed()  # CREATED → PLACED
    order.proceed()  # PLACED → SHIPPED
    order.cancel()   #  Should be blocked
    order.proceed()  # SHIPPED → DELIVERED
    order.cancel()   #  Should be blocked


##command pattern
from core.command.command_concrete import CancelOrderCommand, RefundOrderCommand, ReorderCommand
from core.command.order_invoker import OrderCommandInvoker

if __name__ == "__main__":
    print("\n Command Pattern Example - Order Actions\n")

    invoker = OrderCommandInvoker()

    cancel = CancelOrderCommand(order_id=101)
    refund = RefundOrderCommand(order_id=101, amount=499.99)
    reorder = ReorderCommand(order_id=101)

    invoker.execute_command(cancel)
    invoker.execute_command(refund)
    invoker.execute_command(reorder)

    invoker.show_history()


##Template Method Pattern

from core.template.concrete_payment_processors import RazorpayProcessor, PayPalProcessor, StripeProcessor

if __name__ == "__main__":
    print("\n Template Method Pattern Example - Payment Flow\n")

    razorpay = RazorpayProcessor()
    paypal = PayPalProcessor()
    stripe = StripeProcessor()

    razorpay.process_payment()
    paypal.process_payment()
    stripe.process_payment()


##Chain of Responsibility Pattern

from core.chain.concrete_handlers import LoginValidator, CartValidator, PaymentValidator, AddressValidator

if __name__ == "__main__":
    print("\n Chain of Responsibility Pattern Example - Order Validation\n")

    # Setup handlers
    login = LoginValidator()
    cart = CartValidator()
    payment = PaymentValidator()
    address = AddressValidator()

    login.set_next(cart).set_next(payment).set_next(address)

    # Valid Request
    print(" Validating Order 1:")
    request1 = {
        "user_logged_in": True,
        "cart_items": ["item1", "item2"],
        "payment_method": "upi",
        "delivery_address": "123, Ecom St."
    }
    login.handle(request1)

    # Invalid Request
    print("\n Validating Order 2:")
    request2 = {
        "user_logged_in": True,
        "cart_items": [],
        "payment_method": "cash",
        "delivery_address": ""
    }
    login.handle(request2)

##