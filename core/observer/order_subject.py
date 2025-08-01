from typing import List
from core.observer.order_observers import OrderObserver

class Order:
    def __init__(self, order_id: int):
        self.order_id = order_id
        self.status = "CREATED"
        self._observers: List[OrderObserver] = []

    def attach(self, observer: OrderObserver):
        self._observers.append(observer)

    def detach(self, observer: OrderObserver):
        self._observers.remove(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self.order_id, self.status)

    def update_status(self, new_status: str):
        print(f"\n Order {self.order_id}: Status changed from {self.status} to {new_status}")
        self.status = new_status
        self.notify()
