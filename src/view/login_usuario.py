import flet as ft
from src.model.usuario import Usuario

class LoginUsuario(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/login"

        self.title = "CheckHQ"
        self.bgcolor = "#000000"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"
        self.width = 750
        self.height = 750

        logo = ft.Image(
                        src="assets/logo.png",
                        width=200,
                        height=200
                    )
        
        titulo = ft.Text(value="Bem Vindo novamente ao CheckHQ !", 
                         color="#F0FFE3", 
                         size=30)

        subtitulo = ft.Text(value="Acesse sua conta para organizar as suas HQs!", 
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

        botao_entrar = ft.Button(content="Entrar", 
                                 width=250, 
                                 on_click=self.entrar, 
                                 bgcolor="#E10E0E",
                                 color="#CFEEE6")

        cadastro = ft.TextButton(content="Não tem uma conta? Cadastre-se", 
                                 style=ft.ButtonStyle(color="#CFEEE6"), 
                                 on_click=self.ir_para_cadastro)

        self.controls = [logo, 
                         titulo, 
                         subtitulo, 
                         self.login, 
                         self.senha,
                         botao_entrar, 
                         cadastro]

    async def entrar(self, e):
            login = self.login.value
            senha = self.senha.value
    
            resultado = Usuario().verificar(login, senha)
    
            if resultado:
                self.pagina.show_dialog(ft.SnackBar(content="Login efetuado com sucesso!", bgcolor="#21CA21"))
                self.pagina.session.store.set("usuario_logado", resultado)
                self.pagina.navigate("/principal")
            else:
                self.pagina.show_dialog(ft.SnackBar(content="Erro ao efetuar login. Usuário ou senha incorretos!", bgcolor="#FF0000"))

    def ir_para_cadastro(self, e):
        self.pagina.navigate("/cadastro")