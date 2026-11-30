import flet as ft
from src.model.usuario import Usuario

def main(pagina:ft.Page):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/login"

        self.title = "                                                                                                                                                                                       Zezinho Finanças"
        self.bgcolor = "#000000"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"
        self.width = 750
        self.height = 750

        logo = ft.Image(
                        src="assets/logo.png",
                        width=250,
                        height=250
                    )

        self.controls = (logo)

        