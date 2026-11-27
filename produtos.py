from dados import produtos


def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")

    nome = input("Nome: ").strip()

    if not nome:
        print("O nome é obrigatório!")
        return

    try:
        preco = float(input("Preço: "))
        quantidade = int(input("Quantidade: "))

        if preco <= 0 or quantidade < 0:
            print("Preço deve ser positivo e quantidade não pode ser negativa!")
            return

    except ValueError:
        print("Digite valores numéricos válidos!")
        return

    codigo = max(
        [p["codigo"] for p in produtos],
        default=0
    ) + 1

    produto = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    produtos.append(produto)

    print("Produto cadastrado com sucesso!")


def listar_produtos():
    print("\n--- LISTA DE PRODUTOS ---")

    if not produtos:
        print("Nenhum produto cadastrado!")
        return

    for produto in produtos:
        print(
            f"Código: {produto['codigo']} | "
            f"Nome: {produto['nome']} | "
            f"Preço: R$ {produto['preco']:.2f} | "
            f"Estoque: {produto['quantidade']}"
        )


def buscar_produto():
    codigo = input("Digite o código do produto: ")

    if not codigo.isdigit():
        print("Código inválido!")
        return

    for produto in produtos:
        if produto["codigo"] == int(codigo):
            print(produto)
            return

    print("Produto não encontrado!")


def alterar_produto():
    codigo = input("Código do produto: ")

    if not codigo.isdigit():
        print("Código inválido!")
        return

    for produto in produtos:
        if produto["codigo"] == int(codigo):

            nome = input("Novo nome: ").strip()

            try:
                preco = float(input("Novo preço: "))
                quantidade = int(input("Nova quantidade: "))

                if not nome or preco <= 0 or quantidade < 0:
                    print("Dados inválidos!")
                    return

            except ValueError:
                print("Digite valores válidos!")
                return

            produto["nome"] = nome
            produto["preco"] = preco
            produto["quantidade"] = quantidade

            print("Produto atualizado!")
            return

    print("Produto não encontrado!")


def excluir_produto():
    codigo = input("Código do produto: ")

    if not codigo.isdigit():
        print("Código inválido!")
        return

    for produto in produtos:
        if produto["codigo"] == int(codigo):
            produtos.remove(produto)
            print("Produto excluído!")
            return

    print("Produto não encontrado!")