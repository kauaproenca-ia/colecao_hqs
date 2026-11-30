import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView

def main(pagina:ft.Page):

    pagina.title = "CheckHQ"
    pagina.bgcolor = "#0D0E10"
    pagina.padding = 0

    def mudar_rota(e):

        pagina.views.clear()

        if pagina.route == "/cadastro":
            pagina.views.append(CadastroUsuarioView(pagina))

        elif pagina.route == "/login":
            pagina.views.append(ft.View(
                                        route="/login",
                                        bgcolor="#0D0E10",
                                        controls=[ft.Text("Login do CheckHQ",
                                                        color="#FFFFFF",
                                                        size=30)]))

        pagina.update()

    pagina.on_route_change = mudar_rota

    pagina.navigate("/cadastro")

ft.run(main)