import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario import LoginUsuario
from src.view.tela_inicial import PrincipalView
from src.view.visao_geral import VisaoGeralDasHQs
from src.view.adicionar_hq import AdicionarHQView
from src.view.vista_por_serie import VistaPorSerieView

def main(pagina:ft.Page):

    pagina.title = "CheckHQ"
    pagina.bgcolor = "#0D0E10"
    pagina.padding = 0

    def mudar_rota(e):

        indice = e.control.selected_index

        if indice == 0:
            pagina.navigate("/visaogeral")

        elif indice == 1:
            pagina.navigate("/series")

        elif indice == 2:
            pagina.navigate("/adicionarhq")

        elif indice == 3:
            pagina.navigate("/login")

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
            pagina.views.append(CadastroUsuarioView(pagina))

        elif pagina.route == "/login":
            pagina.views.append(LoginUsuario(pagina))

        elif pagina.route == "/principal":
            tela_principal = PrincipalView(pagina)
            tela_principal.navigation_bar = barra_navegacao
            pagina.views.append(tela_principal)

        elif pagina.route == "/visaogeral":
            tela_visao_geral = VisaoGeralDasHQs(pagina)
            tela_visao_geral.navigation_bar = barra_navegacao
            pagina.views.append(tela_visao_geral)

        elif pagina.route == "/adicionarhq":
            tela = AdicionarHQView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)

        elif pagina.route == "/series":
            tela = VistaPorSerieView(pagina)
            tela.navigation_bar = barra_navegacao
            pagina.views.append(tela)

        pagina.update()

    pagina.on_route_change = roteamento
    roteamento()

    pagina.navigate("/cadastro")

ft.run(main)