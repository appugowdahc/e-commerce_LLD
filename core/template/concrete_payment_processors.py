from core.template.base_payment_processor import PaymentProcessor

class RazorpayProcessor(PaymentProcessor):
    def authenticate(self):
        print(" Authenticating Razorpay API...")

    def execute(self):
        print(" Executing Razorpay transaction...")


class PayPalProcessor(PaymentProcessor):
    def authenticate(self):
        print(" Logging into PayPal account...")

    def execute(self):
        print(" Charging via PayPal...")


class StripeProcessor(PaymentProcessor):
    def authenticate(self):
        print(" Validating Stripe token...")

    def execute(self):
        print(" Processing Stripe charge...")
