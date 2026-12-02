from logica import filtrar_livros
from carrinho import adicionar_ao_carrinho, remover_do_carrinho, total_carrinho
from fatura import fatura, acabar_compra

def ler_preco(msg):
    val = input(msg).strip()
    if val == "":
        return None
    try:
        return float(val)
    except ValueError:
        print("Preço inválido, a ignorar")
        return None


def consultar_livros(livros):
    g = input("Género (Enter para ignorar): ")
    a = input("Autor (Enter para ignorar): ")
    t = input("Título (Enter para ignorar): ")
    p_min = ler_preco("Preço mínimo (Enter para ignorar): ")
    p_max = ler_preco("Preço máximo (Enter para ignorar): ")

    resultados = filtrar_livros(livros, g, a, t, p_max, p_min)

    if len(resultados) == 0:
        print("Não existem livros com essas características")
        return

    for l in resultados:
        print(l["codigo"], l["titulo"], l["genero"], l["preco"], l["stock"], sep=" | ")


def adicionar(livros, carrinho):
    cod = input("Código do livro: ")
    qtd = input("Quantidade: ")
    erro = adicionar_ao_carrinho(carrinho, livros, cod, qtd)
    if erro is not None:
        print(erro)
    else:
        print("Livro adicionado ao carrinho")


def remover(livros, carrinho):
    cod = input("Código do livro: ")
    qtd = input("Quantidade: ")
    erro = remover_do_carrinho(carrinho, livros, cod, qtd)
    if erro is not None:
        print(erro)
    else:
        print("Livro removido do carrinho")


def mostrar_carrinho(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("O carrinho está vazio")
        return

    for item in carrinho:
        for l in livros:
            if l["codigo"] == item["codigo"]:
                print(l["titulo"], item["quantidade"], l["preco"], sep=" | ")
                break

    sub, tot = total_carrinho(livros, carrinho, promo)
    print("Subtotal:", round(sub, 2), "€")
    print("Total a pagar:", round(tot, 2), "€")


def pagar(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("O carrinho está vazio")
        return

    print(fatura(livros, carrinho, promo))
    acabar_compra(livros, carrinho)
    print("Compra concluída")


def menu_comprar(livros, carrinho, promo):
    while True:
        print("\n1 - Adicionar / 2 - Remover / 3 - Ver carrinho / 4 - Pagar / 5 - Voltar")
        op = input("Opção: ")
        if op == "1":
            adicionar(livros, carrinho)
        elif op == "2":
            remover(livros, carrinho)
        elif op == "3":
            mostrar_carrinho(livros, carrinho, promo)
        elif op == "4":
            pagar(livros, carrinho, promo)
        elif op == "5":
            return
        else:
            print("Opção inválida")


def menu(livros, carrinho, promo):
    while True:
        print("\n1 - Consultar livros / 2 - Comprar / 3 - Sair")
        op = input("Opção: ")
        if op == "1":
            consultar_livros(livros)
        elif op == "2":
            menu_comprar(livros, carrinho, promo)
        elif op == "3":
            break
        else:
            print("Opção inválida")