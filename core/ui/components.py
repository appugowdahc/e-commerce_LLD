from abc import ABC, abstractmethod

# Button interface
class Button(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

# Image interface
class Image(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

# Text interface
class Text(ABC):
    @abstractmethod
    def render(self) -> str:
        pass
