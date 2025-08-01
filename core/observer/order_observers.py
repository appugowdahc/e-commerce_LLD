from abc import ABC, abstractmethod

class OrderObserver(ABC):
    @abstractmethod
    def update(self, order_id: int, status: str):
        pass


class EmailService(OrderObserver):
    def update(self, order_id: int, status: str):
        print(f" EmailService: Order {order_id} is now {status}.")


class SMSService(OrderObserver):
    def update(self, order_id: int, status: str):
        print(f" SMSService: Order {order_id} is now {status}.")


class InventoryService(OrderObserver):
    def update(self, order_id: int, status: str):
        print(f" InventoryService: Processing status change of Order {order_id} to {status}.")
