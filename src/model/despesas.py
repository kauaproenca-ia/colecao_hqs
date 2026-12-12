from src.database.conexao import Conexao

class Despesas:
    def __init__(self):
        pass

    @staticmethod
    def incluir(titulo:str, numero_edicao:int, editora:str, ano:int, artista:str) -> int:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao conectar")
            return None

        try:
            cursor.execute("""
                            INSERT INTO tb_edicoes(titulo, numero_edicao, editora, ano, artista_capa)
                            VALUES (%s, %s, %s, %s, %s)
                            """, [titulo, numero_edicao, editora, ano, artista])

            id_despesa = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_despesa
        except Exception as e:
            print(f"deu erro aqui {e}")
            return None
    
    @staticmethod
    def recuperar_todos(usuario_id:int) -> list:
        co, cu = Conexao().conectar()
        if not co:
            print("erro ao tentar conectar")
            return None
        
        try:
            cu.execute("""
                        SELECT id, titulo, numero_edicao, editora, ano, artista_capa
                        FROM tb_edicoes
                        WHERE usuario_id = %s
                    """, [usuario_id])
            resultado = cu.fetchall()
            co.commit()
            co.close()
            return resultado
        
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return None
    
    @staticmethod
    def recuperar_por_categoria(login:str, id_categoria:int) -> list:
        co, cu = Conexao().conectar()
        if not co:
            print("erro ao tentar conectar")
            return None

        try:
            cu.execute("select * from tb_edicoes where login = %s and id_categoria = %s",
                           [login, id_categoria])
            resultado = cu.fetchall()
            co.commit()
            co.close()
            return resultado
        
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return None
        
    @staticmethod
    def excluir(id_despesa:int) -> bool:
        co, cu = Conexao().conectar()
        if not co:
            print("erro ao tentar conectar")
            return None
        
        try:
            cu.execute("""
                            DELETE FROM tb_edicoes
                            WHERE id = '%s';
                            """,
                            [id_despesa])
            co.commit()
            co.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False
        
    @staticmethod    
    def alterar(id:int, usuario_id:int, titulo:str, numero_edicao:int, editora:str, ano:int, artista:str) -> bool:
        co, cu = Conexao().conectar()
        if not co:
            print("erro ao tentar conectar")
            return None

        try:
            cu.execute("""
                            UPDATE tb_edicoes SET
                            titulo = %s,
                            numero_edicao = %s,
                            editora = %s,
                            ano = %s,
                            artista_capa = %s
                        WHERE
                            id = %s
                            AND id_usuario = %s;
                            """,
                        [titulo, numero_edicao, editora, ano, artista, id, usuario_id])
            
            co.commit()
            co.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False