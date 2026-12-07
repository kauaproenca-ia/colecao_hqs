import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario import LoginUsuario
from src.view.tela_inicial import PrincipalView
from src.view.visao_geral import VisaoGeralDasHQs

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

        elif pagina.route == "/visaogeral":
            pagina.views.append(VisaoGeralDasHQs(pagina))

    barra_navegacao = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.DASHBOARD, label="Visão Geral"),
            ft.NavigationBarDestination(icon=ft.Icons.AUTO_STORIES, label="Vista por série"),
            ft.NavigationBarDestination(icon=ft.Icons.ADD_CIRCLE, label="Adicionar HQ"),
            ft.NavigationBarDestination(icon=ft.Icons.LOGOUT, label="Sair"),
        ],
        on_change=mudar_rota
    )

    def roteamento(e=None):
        pagina.views.clear()

        if pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)

        elif pagina.route == "/login":
            tela_login_usuario = LoginUsuario(pagina)
            pagina.views.append(tela_login_usuario)

        elif pagina.route == "/principal":
            tela_principal = PrincipalView(pagina)
            tela_principal.navigation_bar = barra_navegacao
            pagina.views.append(tela_principal)

        elif pagina.route == "/visaogeral":
            tela_visao_geral = VisaoGeralDasHQs(pagina)
            pagina.views.append(tela_visao_geral)
        
        pagina.update()

    pagina.on_route_change = roteamento
    roteamento()

    pagina.navigate("/cadastro")

ft.run(main)