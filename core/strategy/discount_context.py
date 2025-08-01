from core.strategy.discount_strategy import DiscountStrategy

class DiscountContext:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def calculate_price(self, total: float) -> float:
        return self.strategy.apply_discount(total)
