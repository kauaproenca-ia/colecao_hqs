import flet as ft
from src.model.despesas import Despesas

class VisaoGeralDasHQs(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__(bgcolor = "#000000")

        self.pagina = pagina
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.route = "/visaogeral"

        self.dados_usuario = pagina.session.store.get("usuario_logado")
        self.lista_despesas = []

        titulo = ft.Text(value="Visualize todas as suas HQs!",
                         color="#ffffff",
                         size=30)

        logo = ft.Image(
        src="assets/versao_visao_geral.png",
        width=200,
        height=200)

        self.tabela_hqs = ft.DataTable(columns=[ft.DataColumn(label="ID DA DESPESA"),
                                                ft.DataColumn(label="TÍTULO"),
                                                ft.DataColumn(label="NÚMERO DA EDIÇÃO"),
                                                ft.DataColumn(label="EDITORA"),
                                                ft.DataColumn(label="ANO"),
                                                ft.DataColumn(label="ARTISTA")],
                                                rows=self.lista_despesas, 
                                                heading_row_color="#ffffff")

        botao_despesas = ft.Button(icon=ft.Icon(ft.Icons.REMOVE_RED_EYE),
                                   bgcolor="#7392f7",
                                   color="#ffffff",
                                   on_click=self.recuperar_despesas
                                   )

        self.controls = [logo,titulo,botao_despesas, self.tabela_hqs]

    def recuperar_despesas(self, e=None):
        self.lista_despesas.clear()
        categorias = Despesas().recuperar_todos(self.dados_usuario)

        for x in categorias:
            dados_linha = ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(x.get("id")))),
                    ft.DataCell(ft.Text(str(x.get("titulo")))),
                    ft.DataCell(ft.Text(str(x.get("numero_edicao")))),
                    ft.DataCell(ft.Text(str(x.get("editora")))),
                    ft.DataCell(ft.Text(str(x.get("ano")))),
                    ft.DataCell(ft.Text(str(x.get("artista_capa"))))
                ])

            self.lista_despesas.append(dados_linha)

        self.tabela_hqs.rows = self.lista_despesas
        self.pagina.update()