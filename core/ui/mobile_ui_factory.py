from core.ui.components import Button, Image, Text
from core.ui.abstract_factory import UIFactory

class MobileButton(Button):
    def render(self) -> str:
        return "Rendered Mobile Button"

class MobileImage(Image):
    def render(self) -> str:
        return "Rendered Mobile Image"

class MobileText(Text):
    def render(self) -> str:
        return "Rendered Mobile Text"

class MobileUIFactory(UIFactory):
    def create_button(self) -> Button:
        return MobileButton()

    def create_image(self) -> Image:
        return MobileImage()

    def create_text(self) -> Text:
        return MobileText()
