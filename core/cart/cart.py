from core.product.base_product import BaseProduct

class Cart:
    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(Cart, cls).__new__(cls)
            cls.__instance.products = []
        return cls.__instance

    def add_product(self, product: BaseProduct):
        self.products.append(product)

    def remove_product(self, product: BaseProduct):
        self.products.remove(product)

    def list_products(self):
        return self.products

    def clear_cart(self):
        self.products = []

    def total_price(self):
        return sum(p.get_price() for p in self.products)
