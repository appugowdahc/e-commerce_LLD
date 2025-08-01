from core.payment.gateway_interface import PaymentGateway
from core.payment.razorpay_sdk import RazorpayAPI
from core.payment.paypal_sdk import PayPalAPI

class RazorpayAdapter(PaymentGateway):
    def __init__(self):
        self.razorpay = RazorpayAPI()

    def pay(self, amount: float) -> str:
        paise = int(amount * 100)
        return self.razorpay.make_payment(paise)

class PayPalAdapter(PaymentGateway):
    def __init__(self):
        self.paypal = PayPalAPI()

    def pay(self, amount: float) -> str:
        dollars = amount / 80  # Assume ₹80 = $1
        return self.paypal.send_money(dollars)
