from src.database.conexao import Conexao
class Edicao:
    @staticmethod
    def incluir(titulo, numero_edicao, editora, ano, artista, usuario_id, id_categoria=None):
        conexao, cursor = Conexao.conectar()
        if not conexao:
            return None
        try:
            cursor.execute(
                """
                INSERT INTO tb_edicoes
                    (titulo, numero_edicao, editora, ano, artista_capa, usuario_id, id_categoria)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (titulo, numero_edicao, editora, ano, artista or None, usuario_id, id_categoria),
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
                SELECT e.id, e.titulo, e.numero_edicao, e.editora, e.ano,
                       e.artista_capa, c.nome_categoria
                FROM tb_edicoes e
                LEFT JOIN tb_categorias c ON c.id_categoria = e.id_categoria
                WHERE e.usuario_id = %s
                ORDER BY e.titulo, e.numero_edicao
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
                SELECT e.numero_edicao, e.editora, e.ano, e.artista_capa, c.nome_categoria
                FROM tb_edicoes e
                LEFT JOIN tb_categorias c ON c.id_categoria = e.id_categoria
                WHERE e.usuario_id = %s AND e.titulo = %s
                ORDER BY e.numero_edicao ASC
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