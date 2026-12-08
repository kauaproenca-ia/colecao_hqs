import flet as ft
from src.model.edicao import Edicao

class AdicionarHQView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__(route="/adicionarhq")
        self.pagina = pagina
        self.bgcolor = "#0D0E10"
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        usuario = pagina.session.store.get("usuario_logado")
        if usuario:
            self.usuario_id = usuario.get("id")
        else:
            self.usuario_id = None

        self.titulo = ft.TextField(
            label="Título / Série",
            hint_text="Ex.: Batman",
            width=420,
            border_color="#CFEEE6",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#CFEEE6"),
        )

        self.numero = ft.TextField(
            label="Número da edição",
            keyboard_type=ft.KeyboardType.NUMBER,
            width=420,
            border_color="#CFEEE6",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#CFEEE6"),
        )

        self.editora = ft.TextField(
            label="Editora",
            width=420,
            border_color="#CFEEE6",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#CFEEE6"),
        )

        self.ano = ft.TextField(
            label="Ano",
            keyboard_type=ft.KeyboardType.NUMBER,
            width=420,
            border_color="#CFEEE6",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#CFEEE6"),
        )

        self.artista = ft.TextField(
            label="Artista da capa",
            width=420,
            border_color="#CFEEE6",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#CFEEE6"),
        )

        self.botao_salvar = ft.Button(
            "Salvar HQ",
            icon=ft.Icons.SAVE,
            width=420,
            bgcolor="#E10E0E",
            color="#FFFFFF",
            on_click=self.salvar,
        )

        self.mensagem = ft.Text("", color="#FFFFFF", size=16)

        self.controls = [
            ft.Text("Adicionar HQ", size=28, color="#FFFFFF", weight=ft.FontWeight.BOLD),
            self.titulo,
            self.numero,
            self.editora,
            self.ano,
            self.artista,
            self.botao_salvar,
            self.mensagem,
        ]

    def mostrar_mensagem(self, texto, cor):
        self.mensagem.value = texto
        self.mensagem.color = cor
        self.pagina.update()

    def salvar(self, e=None):
        titulo = self.titulo.value.strip()
        editora = self.editora.value.strip()
        artista = self.artista.value.strip()
        numero_texto = self.numero.value.strip()
        ano_texto = self.ano.value.strip()

        if titulo == "" or editora == "" or numero_texto == "" or ano_texto == "":
            self.mostrar_mensagem("Preencha título, número, editora e ano.", "#FF5252")
            return

        try:
            numero = int(numero_texto)
            ano = int(ano_texto)
        except ValueError:
            self.mostrar_mensagem("Número e ano devem ser inteiros.", "#FF5252")
            return

        if not self.usuario_id:
            self.mostrar_mensagem("Erro: Usuário não está logado! Faça login novamente.", "#FF5252")
            return

        salvou = Edicao.incluir(titulo, numero, editora, ano, artista, self.usuario_id)

        if salvou:
            self.titulo.value = ""
            self.numero.value = ""
            self.editora.value = ""
            self.ano.value = ""
            self.artista.value = ""
            self.mostrar_mensagem("HQ cadastrada com sucesso!", "#4CAF50")
        else:
            self.mostrar_mensagem("Erro ao salvar no banco. Verifique o terminal.", "#FF5252")
