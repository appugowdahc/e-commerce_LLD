class RazorpayAPI:
    def make_payment(self, amount_in_paise: int):
        return f"Paid ₹{amount_in_paise / 100:.2f} via Razorpay"
