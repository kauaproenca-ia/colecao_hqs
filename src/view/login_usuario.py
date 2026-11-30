import flet as ft
from src.model.usuario import Usuario

class CadastroUsuario(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/login"

        self.title = "CheckHQ"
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
        