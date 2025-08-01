from core.ui.components import Button, Image, Text
from core.ui.abstract_factory import UIFactory

class DesktopButton(Button):
    def render(self) -> str:
        return "Rendered Desktop Button"

class DesktopImage(Image):
    def render(self) -> str:
        return "Rendered Desktop Image"

class DesktopText(Text):
    def render(self) -> str:
        return "Rendered Desktop Text"

class DesktopUIFactory(UIFactory):
    def create_button(self) -> Button:
        return DesktopButton()

    def create_image(self) -> Image:
        return DesktopImage()

    def create_text(self) -> Text:
        return DesktopText()
