from src.database.conexao import Conexao
class Edicao:
    @staticmethod
    def incluir(titulo, numero_edicao, editora, ano, artista, usuario_id):
        conexao, cursor = Conexao.conectar()
        if not conexao:
            return None
        try:
            cursor.execute(
                """
                INSERT INTO tb_edicoes
                    (titulo, numero_edicao, editora, ano, artista_capa, usuario_id)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (titulo, numero_edicao, editora, ano, artista, usuario_id),
            )
            conexao.commit()
            return cursor.lastrowid
        except Exception as e:
            print(f"Erro ao incluir HQ: {e}")
            return None
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def recuperar_todos(usuario_id):
        conexao, cursor = Conexao.conectar()
        if not conexao:
            return []
        try:
            cursor.execute(
                """
                SELECT id, titulo, numero_edicao, editora, ano, artista_capa
                FROM tb_edicoes
                WHERE usuario_id = %s
                ORDER BY titulo, numero_edicao
                """,
                (usuario_id,),
            )
            return cursor.fetchall()
        except Exception as e:
            print(f"Erro ao recuperar HQs: {e}")
            return []
        finally:
            cursor.close()
            conexao.close()

    @staticmethod
    def recuperar_por_serie(usuario_id, titulo):
        conexao, cursor = Conexao.conectar()
        if not conexao:
            return []
        try:
            cursor.execute(
                """
                SELECT numero_edicao, editora, ano, artista_capa
                FROM tb_edicoes
                WHERE usuario_id = %s AND titulo = %s
                ORDER BY numero_edicao ASC
                """,
                (usuario_id, titulo),
            )
            return cursor.fetchall()
        except Exception as e:
            print(f"Erro ao filtrar série: {e}")
            return []
        finally:
            cursor.close()
            conexao.close()