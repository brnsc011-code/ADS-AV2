from dados import clientes


def cadastrar_cliente():
    print("\n--- CADASTRAR CLIENTE ---")

    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not telefone:
        print("Preencha todos os campos!")
        return

    codigo = max(
        [c["codigo"] for c in clientes],
        default=0
    ) + 1

    cliente = {
        "codigo": codigo,
        "nome": nome,
        "telefone": telefone
    }

    clientes.append(cliente)

    print("Cliente cadastrado com sucesso!")


def listar_clientes():
    print("\n--- LISTA DE CLIENTES ---")

    if not clientes:
        print("Nenhum cliente cadastrado!")
        return

    for cliente in clientes:
        print(
            f"Código: {cliente['codigo']} | "
            f"Nome: {cliente['nome']} | "
            f"Telefone: {cliente['telefone']}"
        )


def buscar_cliente():
    codigo = input("Digite o código do cliente: ")

    if not codigo.isdigit():
        print("Código inválido!")
        return

    for cliente in clientes:
        if cliente["codigo"] == int(codigo):
            print(cliente)
            return

    print("Cliente não encontrado!")


def alterar_cliente():
    codigo = input("Código do cliente: ")

    if not codigo.isdigit():
        print("Código inválido!")
        return

    for cliente in clientes:
        if cliente["codigo"] == int(codigo):

            nome = input("Novo nome: ").strip()
            telefone = input("Novo telefone: ").strip()

            if not nome or not telefone:
                print("Preencha todos os campos!")
                return

            cliente["nome"] = nome
            cliente["telefone"] = telefone

            print("Cliente atualizado!")
            return

    print("Cliente não encontrado!")


def excluir_cliente():
    codigo = input("Código do cliente: ")

    if not codigo.isdigit():
        print("Código inválido!")
        return

    for cliente in clientes:
        if cliente["codigo"] == int(codigo):
            clientes.remove(cliente)
            print("Cliente excluído!")
            return

    print("Cliente não encontrado!")