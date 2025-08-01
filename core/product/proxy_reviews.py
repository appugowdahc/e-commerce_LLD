import time

class ProductReviews:
    def __init__(self, product_id: int):
        self.product_id = product_id
        self.reviews = []
        self.load_reviews()

    def load_reviews(self):
        print(f" Fetching reviews for product ID: {self.product_id}...")
        time.sleep(2)  # Simulate delay
        self.reviews = [
            "⭐️⭐️⭐️⭐️ Great product!",
            "⭐️⭐️⭐️ Value for money.",
            "⭐️⭐️⭐️⭐️⭐️ Exceeded expectations!"
        ]
        print(" Reviews loaded.")

    def get_reviews(self):
        return self.reviews


# Proxy class
class ProductReviewsProxy:
    def __init__(self, product_id: int):
        self.product_id = product_id
        self._real_reviews = None

    def get_reviews(self):
        if self._real_reviews is None:
            self._real_reviews = ProductReviews(self.product_id)
        return self._real_reviews.get_reviews()
