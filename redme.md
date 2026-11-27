# Sistema de Gerenciamento de Loja

## Sobre o projeto

Este projeto consiste no desenvolvimento de um sistema simples de gerenciamento de loja utilizando a linguagem Python.

O objetivo é facilitar o controle de produtos e clientes, permitindo realizar operações de cadastro, consulta, alteração e exclusão diretamente pelo terminal.

## Funcionalidades

### Produtos
- Cadastrar produtos.
- Listar produtos.
- Buscar produtos pelo código.
- Alterar informações dos produtos.
- Excluir produtos.

### Clientes
- Cadastrar clientes.
- Listar clientes.
- Buscar clientes pelo código.
- Alterar informações dos clientes.
- Excluir clientes.

## Tecnologias utilizadas

- Python 3
- VS Code
- Git
- GitHub

## Organização dos arquivos

```text
sistema_loja/
│
├── main.py
├── produtos.py
├── clientes.py
├── dados.py
└── README.md
```

- **main.py:** contém o menu principal do sistema.
- **produtos.py:** realiza o gerenciamento dos produtos.
- **clientes.py:** realiza o gerenciamento dos clientes.
- **dados.py:** armazena os dados utilizando listas Python.

## Como executar o projeto

1. Instale o Python no computador.
2. Abra a pasta do projeto no VS Code.
3. Abra o terminal.
4. Execute o seguinte comando:

```bash
python main.py
```

5. Escolha as opções disponíveis no menu para utilizar o sistema.

## Armazenamento de dados

Os dados são armazenados temporariamente em listas Python, permanecendo disponíveis somente enquanto o programa estiver em execução.

Ao encerrar o sistema, as informações cadastradas serão perdidas.

## Objetivo acadêmico

O projeto foi desenvolvido com o objetivo de aplicar conhecimentos de programação em Python, utilizando funções, listas, estruturas condicionais, repetições, organização de módulos e controle de versão com Git e GitHub.

## Autor

Desenvolvido individualmente como atividade acadêmica.