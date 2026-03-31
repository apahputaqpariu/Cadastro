from cadastro import cadastrar_aluno  # corrigido aqui
from select import listar_alunos
from update import atualizar_aluno
from delete import deletar_aluno
from conexao import conectar_banco

def criar_tabela():
    conn = conectar_banco()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            data_nascimento VARCHAR(10),
            cpf VARCHAR(14) UNIQUE
        )
        """)
        conn.commit()
        cursor.close()
        conn.close()

def menu():
    while True:
        print("""

=================================
        SISTEMA ESCOLA
=================================

1 - Cadastrar aluno
2 - Listar alunos
3 - Atualizar aluno
4 - Excluir aluno
5 - Sair
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno()

        elif opcao == "2":
            listar_alunos()

        elif opcao == "3":
            atualizar_aluno()

        elif opcao == "4":
            deletar_aluno()

        elif opcao == "5":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    criar_tabela()
    menu()