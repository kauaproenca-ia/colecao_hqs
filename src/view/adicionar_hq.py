import flet as ft
from src.model.edicao import Edicao

class AdicionarHQView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        pagina.route = "/adicionarhq"
        self.pagina = pagina
        self.bgcolor = "#0D0E10"
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        usuario = pagina.session.store.get("usuario_logado")
        self.usuario_id = usuario.get("id") if usuario else None

        estilo = dict(
            width=420,
            border_color="#CFEEE6",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#CFEEE6"),
        )

        self.titulo = ft.TextField(label="Título / Série", hint_text="Ex.: Batman", **estilo)
        self.numero = ft.TextField(label="Número da edição", keyboard_type=ft.KeyboardType.NUMBER, **estilo)
        self.editora = ft.TextField(label="Editora", **estilo)
        self.ano = ft.TextField(label="Ano", keyboard_type=ft.KeyboardType.NUMBER, **estilo)
        self.artista = ft.TextField(label="Artista da capa", **estilo)

        self.controls = [
            ft.Column(
                [
                    ft.Text("Adicionar HQ", size=28, color="#FFFFFF", weight=ft.FontWeight.BOLD),
                    self.titulo,
                    self.numero,
                    self.editora,
                    self.ano,
                    self.artista,
                    ft.Button(
                        "Salvar HQ",
                        icon=ft.Icons.SAVE,
                        width=420,
                        bgcolor="#E10E0E",
                        color="#FFFFFF",
                        on_click=self.salvar,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            )
        ]

    def salvar(self, e=None):
        titulo = (self.titulo.value or "").strip()
        editora = (self.editora.value or "").strip()
        artista = (self.artista.value or "").strip()

        if not titulo or not editora or not self.numero.value or not self.ano.value:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Preencha título, número, editora e ano."), bgcolor="#B3261E"))
            return

        try:
            numero = int(self.numero.value)
            ano = int(self.ano.value)
        except ValueError:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Número e ano devem ser inteiros."), bgcolor="#B3261E"))
            return

        if not self.usuario_id:
            self.pagina.route ="/login"
            return

        ok = Edicao.incluir(titulo, numero, editora, ano, artista, self.usuario_id)
        if ok:
            self.titulo.value = ""
            self.numero.value = ""
            self.editora.value = ""
            self.ano.value = ""
            self.artista.value = ""
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("HQ cadastrada!"), bgcolor="#247A45"))
            self.pagina.update()
        else:
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text("Erro ao salvar. Verifique o MySQL."), bgcolor="#B3261E"))