import flet as ft
from src.model.categoria import Categoria
from src.model.despesas import Despesas
from src.model.usuario import Usuario

class VisaoGeralDasHQs(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/visaogeral"

        self.dados_usuario = pagina.session.store.get("usuario_logado")
        self.lista_hqs = []

        titulo = ft.Text(value="Vizualize todas as suas HQs",
                         color="#ffffff",
                         size=30)
        
        logo = ft.Image(
        src="assets/versao_visao_geral.png",
        width=200,
        height=200)

        tabela_hqs = ft.DataTable(columns=[ft.DataColumn(label="ID DA DESPESA"),
                                                ft.DataColumn(label="TÍTULO"),
                                                ft.DataColumn(label="NÚMERO DA EDIÇÃO"),
                                                ft.DataColumn(label="EDITORA"),
                                                ft.DataColumn(label="ANO"),
                                                ft.DataColumn(label="ARTISTA")],
                                                rows=self.lista_despesas)
        
        botao_despesas = ft.Button(icon=ft.Icon(ft.Icons.ADD_BOX_OUTLINED),
                                   bgcolor="#7392f7",
                                   color="#ffffff",
                                   on_click=self.recuperar_despesas
                                   )
        
        self.route = "/despesasview"

        self.controls = [titulo,logo,botao_despesas,tabela_hqs]

    def recuperar_despesas(self):
        self.lista_despesas.clear()
        categorias = Despesas().recuperar_todos(self.dados_usuario)


        for x in categorias:
            id_despesas = x.get("id")
            id_categoria = x.get("titulo")
            data = x.get("numero_edicao")
            hora = x.get("editora")
            descricao = x.get("ano")
            valor = x.get("artista_capa")

            dados_linha = ft.DataRow(cells=[ft.DataCell(content=f"{id_despesas}"),
                                            ft.DataCell(content=f"{id_categoria}"),
                                            ft.DataCell(content=f"{data}"),
                                            ft.DataCell(content=f"{hora}"),
                                            ft.DataCell(content=f"{descricao}"),
                                            ft.DataCell(content=f"{valor}")])

            self.lista_despesas.append(dados_linha)
        self.page.update()   