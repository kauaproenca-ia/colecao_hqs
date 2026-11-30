from src.database.conexao import Conexao

class Despesas:
    def __init__(self):
        pass

    @staticmethod
    def incluir(id:int, titulo:str, numero_edicao:int, ano:str) -> int:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("erro ao conectar")
            return None

        try:
            cursor.execute("""
                            INSERT INTO tb_despesas(id, titulo, numero_edicao, ano)
                            VALUES (%s, %s, %s,%s)
                            """, [id, titulo, numero_edicao, ano])

            id_despesa = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_despesa
        except Exception as e:
            print(f"deu erro aqui {e}")
            return None
    
    @staticmethod
    def recuperar_todos(login:str) -> list:
        co, cu = Conexao().conectar()
        if not co:
            print("erro ao tentar conectar")
            return None
        
        try:
            cu.execute("""select id_despesa,
                                 tb_despesas.login, 
                                 valor, dt_cadastro, 
                                 descricao_despesa, 
                                 tb_despesas.id_categoria, 
                                 tb_categorias.nome_categoria 
                                from tb_despesas
                                inner join tb_categorias on tb_categorias.id_categoria = tb_despesas.id_categoria
                                where tb_despesas.login = %s;""",
                           [login])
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
            cu.execute("select * from tb_despesas where login = %s and id_categoria = %s",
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
                            DELETE FROM tb_despesas
                            WHERE id_despesa = '%s';
                            """,
                            [id_despesa])
            co.commit()
            co.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False
        
    @staticmethod    
    def alterar(id_categoria:int, descricao:str, valor:int, data:str, id_despesa:int, login:str) -> bool:
        co, cu = Conexao().conectar()
        if not co:
            print("erro ao tentar conectar")
            return None

        try:
            cu.execute("""
                            UPDATE tb_despesas SET
                                id_categoria = %s,
                                descricao_despesa = %s,
                                valor = %s,
                                dt_cadastro = %s
                            WHERE
                                id_despesa = %s
                                AND login = %s;
                            """,
                            [id_categoria, descricao, valor, data, id_despesa, login])
            
            co.commit()
            co.close()
            return True
    
        except Exception as e:
            print(f"deu erro aqui: {e}")
            return False