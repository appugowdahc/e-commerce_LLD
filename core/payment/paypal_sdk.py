class PayPalAPI:
    def send_money(self, amount_dollars: float):
        return f"Paid ${amount_dollars:.2f} via PayPal"
