from core.chain.base_handler import Handler

class LoginValidator(Handler):
    def handle(self, request):
        if not request.get("user_logged_in", False):
            print(" User not logged in.")
            return
        print("User is logged in.")
        if self.next_handler:
            self.next_handler.handle(request)


class CartValidator(Handler):
    def handle(self, request):
        if not request.get("cart_items"):
            print(" Cart is empty.")
            return
        print("Cart has items.")
        if self.next_handler:
            self.next_handler.handle(request)


class PaymentValidator(Handler):
    def handle(self, request):
        if request.get("payment_method") not in ["card", "upi", "wallet"]:
            print(" Invalid payment method.")
            return
        print(" Payment method is valid.")
        if self.next_handler:
            self.next_handler.handle(request)


class AddressValidator(Handler):
    def handle(self, request):
        if not request.get("delivery_address"):
            print(" No delivery address provided.")
            return
        print(" Delivery address is present.")
        if self.next_handler:
            self.next_handler.handle(request)
