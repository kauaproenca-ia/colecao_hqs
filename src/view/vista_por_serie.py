import flet as ft
from src.model.edicao import Edicao

class VistaPorSerieView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__(route="/series")
        self.pagina = pagina
        self.bgcolor = "#0D0E10"
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario_id = None

        self.area_botoes = ft.Row(
            controls=[],
            wrap=True,
            alignment=ft.MainAxisAlignment.CENTER,
        )

        self.aviso = ft.Text("Clique em uma série acima para ver as edições.", color="#CFEEE6")

        self.tabela = ft.DataTable(
            heading_row_color="#0099FF",
            columns=[
                ft.DataColumn(ft.Text("EDIÇÃO")),
                ft.DataColumn(ft.Text("EDITORA")),
                ft.DataColumn(ft.Text("ANO")),
                ft.DataColumn(ft.Text("ARTISTA")),
                ft.DataColumn(ft.Text("CATEGORIA")),
            ],
            rows=[],
        )

        self.controls = [
            ft.Text("Vista por Série", size=28, color="#FFFFFF", weight=ft.FontWeight.BOLD),
            ft.Text("Edições em ordem crescente de número.", color="#CFEEE6"),
            self.area_botoes,
            self.aviso,
            ft.Row([self.tabela], scroll=ft.ScrollMode.AUTO, alignment=ft.MainAxisAlignment.CENTER),
        ]

    def did_mount(self):
        usuario = self.pagina.session.store.get("usuario_logado")
        if usuario:
            self.usuario_id = usuario
            self.carregar_botoes()

    def carregar_botoes(self):
        self.area_botoes.controls.clear()
        todas_hqs = Edicao.recuperar_todos(self.usuario_id)
        titulos_adicionados = []

        botao_todas = ft.Button(
            content="Todas as HQs",
            data="TODAS",
            bgcolor="#0099FF",
            color="#FFFFFF",
            on_click=self.filtrar,
        )
        self.area_botoes.controls.append(botao_todas)

        for hq in todas_hqs:
            titulo = hq["titulo"]

            if titulo not in titulos_adicionados:
                titulos_adicionados.append(titulo)

                botao = ft.Button(
                    content=titulo,
                    data=titulo,
                    bgcolor="#1A1C20",
                    color="#FFFFFF",
                    on_click=self.filtrar,
                )
                self.area_botoes.controls.append(botao)

        self.pagina.update()

    def filtrar(self, e):
        titulo_escolhido = e.control.data
        self.tabela.rows.clear()

        if titulo_escolhido == "TODAS":
            hqs_filtradas = Edicao.recuperar_todos(self.usuario_id)
            self.aviso.value = f"{len(hqs_filtradas)} edição(ões) no total."
        else:
            hqs_filtradas = Edicao.recuperar_por_serie(self.usuario_id, titulo_escolhido)
            self.aviso.value = f"{len(hqs_filtradas)} edição(ões) de “{titulo_escolhido}”."

        for hq in hqs_filtradas:
            artista = hq["artista_capa"]
            if not artista:
                artista = "—"

            categoria = hq["nome_categoria"]
            if not categoria:
                categoria = "—"

            linha = ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(hq["numero_edicao"]))),
                    ft.DataCell(ft.Text(str(hq["editora"]))),
                    ft.DataCell(ft.Text(str(hq["ano"]))),
                    ft.DataCell(ft.Text(str(artista))),
                    ft.DataCell(ft.Text(str(categoria))),
                ]
            )
            self.tabela.rows.append(linha)

        self.pagina.update()