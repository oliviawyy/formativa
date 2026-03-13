from database.conexao import Conexao


def recuperar_descricao():
    conexao, cursor = Conexao.conectar()
    cursor.execute("SELECT cod_requisito, descricao, nivel, valor, situacao FROM tb_requisitos")
    requisitos = cursor.fetchall()

    return requisitos

def salvar_descricao(descricao:str, nivel:int, valor:float) -> bool:
    try:
        conexao, cursor = Conexao.conectar()

        cursor.execute("""
                        INSERT INTO tb_requisitos
                            (descricao, nivel, valor, situacao)
                        VALUES
                            (%s, %s, %s, "pendente");
                        """,
                        [descricao, nivel, valor]
                        )
        conexao.commit()
        conexao.close()

        return True
    
    except Exception as erro:
        print(erro)
        return False
    

def excluir_descricao(cod_requisitos:int) -> bool:
    try:
        conexao, cursor = Conexao.conectar()

        cursor.execute("""
        DELETE FROM tb_requisitos
        WHERE cod_requisito = %s
                       
        """,
        [cod_requisitos])
        conexao.commit()

        conexao.close()

        return True
    
    except Exception as erro:
        print(erro)
        return False
    

# atualizar
def mudar_requisitos(codigo:int, status:bool ):
        
        conexao, cursor = Conexao.conectar()

        cursor.execute("""
                        
                        UPDATE tb_requisitos SET situacao = %s
                        WHERE cod_requisito = %s
                        
                        """,

                        [status, codigo]

                        )
        
        conexao.commit()
        conexao.close()