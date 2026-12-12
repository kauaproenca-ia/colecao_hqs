import flet as ft
from src.model.usuario import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/cadastro"

        self.title = "CheckHQ"
        self.bgcolor = "#000000"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.width = 800
        self.height = 800

        logo = ft.Image(src="assets/logo.png", 
                        width=200, 
                        height=200)

        titulo = ft.Text(value="Bem Vindo ao CheckHQ !", 
                         color="#F0FFE3", 
                         size=30)

        subtitulo = ft.Text(value="Crie uma conta para organizar as suas HQs!", 
                            color="#CFEEE6")

        self.login = ft.TextField(label="Login", 
                                  label_style=ft.TextStyle(color="#CFEEE6"), 
                                  border_color="#CFEEE6", 
                                  color="#FFFFFF",)

        self.senha = ft.TextField(label="Senha", 
                                  label_style=ft.TextStyle(color="#CFEEE6"), 
                                  password=True, can_reveal_password=True, 
                                  border_color="#CFEEE6", 
                                  color="#FFFFFF")

        botao_cadastro = ft.Button(content="Cadastrar-se", 
                                   width=250, 
                                   on_click=self.cadastrar, 
                                   bgcolor="#E10E0E", 
                                   color="#CFEEE6")

        botao_voltar = ft.TextButton(content="Já tem uma conta? Entrar", 
                                     style=ft.ButtonStyle(color="#CFEEE6"), 
                                     on_click=self.ir_para_login)

        self.controls = [logo, 
                         titulo, 
                         subtitulo, 
                         self.login, 
                         self.senha, 
                         botao_cadastro, 
                         botao_voltar]
    
    def cadastrar(self):
        usuario = self.login.value
        senha = self.senha.value
        if usuario == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(ft.Text(value="Insira seu login e senha")))

        elif Usuario().cadastrar(usuario, senha):
            self.pagina.show_dialog(ft.SnackBar(content="Usuário cadastrado com sucesso !", bgcolor="#21CA21"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text(value="Falha ao Cadastrar")))

    def ir_para_login(self):
        self.pagina.navigate("/login")