from conexao import conectar_banco
from psycopg2 import Error

def deletar_aluno():

    conn = conectar_banco()

    if conn:

        cursor = conn.cursor()

        id_aluno = input("Digite o ID do aluno que deseja excluir: ")

        sql = "DELETE FROM alunos WHERE id = %s"

        try:
            cursor.execute(sql, (id_aluno,))
            conn.commit()

            print("Aluno excluído com sucesso!")

        except Error as e:
            print(f"Erro ao deletar: {e}")

        finally:
            cursor.close()
            conn.close()