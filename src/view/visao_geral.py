import flet as ft
from src.model.categoria import Categoria
from src.model.despesas import Despesas

class VisaoGeralDasHQs(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        logo = ft.Image(
        src="assets/versao_visao_geral.png",
        width=200,
        height=200)

        self.pagina = pagina

        self.route = "/visaogeral"

        self.controls = [logo]