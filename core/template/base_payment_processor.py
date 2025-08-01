from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    def process_payment(self):
        self.initialize()
        self.authenticate()
        self.execute()
        self.confirm()

    def initialize(self):
        print(" Initializing payment flow...")

    @abstractmethod
    def authenticate(self):
        pass

    @abstractmethod
    def execute(self):
        pass

    def confirm(self):
        print(" Payment confirmed.\n")
