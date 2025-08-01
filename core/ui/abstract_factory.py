from abc import ABC, abstractmethod
from core.ui.components import Button, Image, Text

class UIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_image(self) -> Image:
        pass

    @abstractmethod
    def create_text(self) -> Text:
        pass
