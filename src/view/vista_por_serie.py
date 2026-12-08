import flet as ft
from src.model.edicao import Edicao


class VistaPorSerieView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__(route="/series")
        self.pagina = pagina
        self.bgcolor = "#0D0E10"
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        usuario = pagina.session.store.get("usuario_logado")
        self.usuario_id = usuario.get("id")

        self.seletor = ft.Dropdown(
            label="Selecione uma série",
            width=380,
            options=self._opcoes(),
            color="#FFFFFF",
            border_color="#CFEEE6",
            label_style=ft.TextStyle(color="#CFEEE6"),
            on_select=self.filtrar,
        )

        self.aviso = ft.Text("Escolha uma série para ver as edições.", color="#CFEEE6")

        self.tabela = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("EDIÇÃO")),
                ft.DataColumn(ft.Text("EDITORA")),
                ft.DataColumn(ft.Text("ANO")),
                ft.DataColumn(ft.Text("ARTISTA")),
                ft.DataColumn(ft.Text("CATEGORIA")),
            ],
            rows=[],
            heading_row_color="#293238",
        )

        self.controls = [
            ft.Column(
                [
                    ft.Text("Vista por Série", size=28, color="#FFFFFF", weight=ft.FontWeight.BOLD),
                    ft.Text("Edições em ordem crescente de número.", color="#CFEEE6"),
                    self.seletor,
                    self.aviso,
                    ft.Row([self.tabela], scroll=ft.ScrollMode.AUTO),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=16,
            )
        ]

    def _opcoes(self):
        if not self.usuario_id:
            return []
        hqs = Edicao.recuperar_todos(self.usuario_id)
        titulos = sorted({hq["titulo"] for hq in hqs}, key=str.casefold)
        return [ft.dropdown.Option(key=t, text=t) for t in titulos]

    def filtrar(self, e=None):
        titulo = self.seletor.value
        self.tabela.rows.clear()

        if not titulo:
            self.aviso.value = "Escolha uma série para ver as edições."
        else:
            hqs = Edicao.recuperar_por_serie(self.usuario_id, titulo)
            self.aviso.value = f"{len(hqs)} edição(ões) de “{titulo}”."
            for hq in hqs:
                self.tabela.rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(str(hq["numero_edicao"]))),
                            ft.DataCell(ft.Text(str(hq["editora"]))),
                            ft.DataCell(ft.Text(str(hq["ano"]))),
                            ft.DataCell(ft.Text(str(hq["artista_capa"] or "—"))),
                            ft.DataCell(ft.Text(str(hq["nome_categoria"] or "—"))),
                        ]
                    )
                )
        self.pagina.update()