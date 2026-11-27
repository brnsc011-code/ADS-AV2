import produtos
import clientes


def menu_produtos():
    while True:
        print("\n--- MENU DE PRODUTOS ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Buscar")
        print("4 - Alterar")
        print("5 - Excluir")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        if opcao == "1":
            produtos.cadastrar_produto()

        elif opcao == "2":
            produtos.listar_produtos()

        elif opcao == "3":
            produtos.buscar_produto()

        elif opcao == "4":
            produtos.alterar_produto()

        elif opcao == "5":
            produtos.excluir_produto()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


def menu_clientes():
    while True:
        print("\n--- MENU DE CLIENTES ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Buscar")
        print("4 - Alterar")
        print("5 - Excluir")
        print("0 - Voltar")

        opcao = input("Escolha: ")

        if opcao == "1":
            clientes.cadastrar_cliente()

        elif opcao == "2":
            clientes.listar_clientes()

        elif opcao == "3":
            clientes.buscar_cliente()

        elif opcao == "4":
            clientes.alterar_cliente()

        elif opcao == "5":
            clientes.excluir_cliente()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


def menu_principal():
    while True:
        print("\n==============================")
        print("     SISTEMA DE GERENCIAMENTO")
        print("             DE LOJA")
        print("==============================")
        print("1 - Gerenciar produtos")
        print("2 - Gerenciar clientes")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_produtos()

        elif opcao == "2":
            menu_clientes()

        elif opcao == "0":
            print("Sistema encerrado!")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu_principal()