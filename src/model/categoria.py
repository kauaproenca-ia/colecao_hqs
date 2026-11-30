from src.database.conexao import Conexao


class Categoria:
    def __int__(self):
        pass

    @staticmethod
    def adicionar(titulo:str, login: str) -> int:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao tentar conectar")
            return None
        try:
            cursor.execute(
                """
                            INSERT INTO tb_categorias(titulo, login)
                            VALUES (%s, %s)
                            """,
                [titulo, login],
            )

            id = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id

        except Exception as e:
            print(f"deu erro aqui: {e}")
            return None

    @staticmethod
    def excluir(id:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao tentar conectar")
            return None
        
        try:
            cursor.execute("""
                            DELETE FROM tb_edicoes
                            WHERE id = '%s';
                            """,
                            [id])
            conexao.commit()
            conexao.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False