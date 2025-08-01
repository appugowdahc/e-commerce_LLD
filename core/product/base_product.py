from abc import ABC, abstractmethod
import copy

class BaseProduct(ABC):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @abstractmethod
    def get_description(self) -> str:
        pass

    def get_price(self) -> float:
        return self.price

    def clone(self):
        return copy.deepcopy(self)
        
