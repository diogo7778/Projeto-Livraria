# Aqui fica a interface em texto: o menu, os pedidos ao utilizador e o que aparece no ecrã.

from logica import filtrar_livros
from carrinho import adicionar_ao_carrinho, remover_do_carrinho, total_carrinho
from fatura import fatura, acabar_compra


def ler_preco(pergunta):
    texto = input(pergunta).strip()

    if texto == "":  # sem valor quer dizer que não se filtra pelo preço
        return None

    try:
        return float(texto)
    except ValueError:
        print("Preço inválido, não vou filtrar pelo preço")
        return None


def consultar_livros(livros):
    genero = input("Género (Enter para ignorar): ")
    autor = input("Autor (Enter para ignorar): ")
    titulo = input("Título (Enter para ignorar): ")
    preco_min = ler_preco("Preço mínimo (Enter para ignorar): ")
    preco_max = ler_preco("Preço máximo (Enter para ignorar): ")

    resultado = filtrar_livros(livros, genero, autor, titulo, preco_max, preco_min)

    if len(resultado) == 0:
        print("Não existem livros com essas características")
        return

    for livro in resultado:
        print(livro["codigo"], livro["titulo"], livro["genero"],
              livro["preço"], livro["stock"], sep=" | ")


def adicionar(livros, carrinho):
    codigo = input("Código do livro: ")
    quantidade = input("Quantidade: ")

    erro = adicionar_ao_carrinho(carrinho, livros, codigo, quantidade)

    if erro is not None:
        print(erro)
    else:
        print("Livro adicionado ao carrinho")


def remover(livros, carrinho):
    codigo = input("Código do livro: ")
    quantidade = input("Quantidade: ")

    erro = remover_do_carrinho(carrinho, livros, codigo, quantidade)

    if erro is not None:
        print(erro)
    else:
        print("Livro removido do carrinho")


def mostrar_carrinho(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("O carrinho está vazio")
        return

    # uma linha por livro: título, quantidade e preço unitário
    for linha in carrinho:
        for livro in livros:
            if livro["codigo"] == linha["codigo"]:
                print(livro["titulo"], linha["quantidade"], livro["preço"], sep=" | ")
                break

    subtotal, total = total_carrinho(livros, carrinho, promo)
    print("Subtotal:", round(subtotal, 2), "€")
    print("Total a pagar:", round(total, 2), "€")


def pagar(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("O carrinho está vazio")
        return

    print(fatura(livros, carrinho, promo))  # fatura agrupada por género
    acabar_compra(livros, carrinho)         # desconta o stock e esvazia o carrinho
    print("Compra concluída")


def menu_comprar(livros, carrinho, promo):
    while True:
        print()
        print("1 - Adicionar / 2 - Remover / 3 - Ver carrinho / 4 - Pagar / 5 - Voltar")
        opcao = input("Opção: ")

        if opcao == "1":
            adicionar(livros, carrinho)
        elif opcao == "2":
            remover(livros, carrinho)
        elif opcao == "3":
            mostrar_carrinho(livros, carrinho, promo)
        elif opcao == "4":
            pagar(livros, carrinho, promo)
        elif opcao == "5":
            return
        else:
            print("Opção inválida")


def menu(livros, carrinho, promo):
    while True:
        print()
        print("1 - Consultar livros / 2 - Comprar / 3 - Sair")
        opcao = input("Opção: ")

        if opcao == "1":
            consultar_livros(livros)
        elif opcao == "2":
            menu_comprar(livros, carrinho, promo)
        elif opcao == "3":
            break
        else:
            print("Opção inválida")
