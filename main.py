import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario import LoginUsuario
from src.view.tela_inicial import PrincipalView

def main(pagina:ft.Page):

    pagina.title = "CheckHQ"
    pagina.bgcolor = "#0D0E10"
    pagina.padding = 0

    def mudar_rota(e):

        pagina.views.clear()

        if pagina.route == "/login":
            pagina.views.append(LoginUsuario(pagina))
        
        elif pagina.route == "/cadastro":
            pagina.views.append(CadastroUsuarioView(pagina))

        elif pagina.route == "/principal":
            pagina.views.append(PrincipalView(pagina))

        pagina.update()

    pagina.on_route_change = mudar_rota

    pagina.navigate("/cadastro")

ft.run(main)