from logica import filtrar
from carrinho import adicionar as add_carrinho, remover as rem_carrinho, total
# distinguir os nomes das funções do menu.py e carrinho.py, para não dar conflito
from fatura import fatura, finalizar

def ler_preco(pergunta):
    resposta = input(pergunta).strip()
    if resposta == "": 
        return None # nao aplica o filtro da pesquisa se o utilizador não der resposta
    try:
        return float(resposta)
    except ValueError:
        print("Preço inválido")
        return None


def consultar_livros(livros):
    # enter ignora os filtros
    qualgenero = input("Género (ou Enter): ") 
    qualautor = input("Autor (ou Enter): ")
    quetitulo = input("Título (ou Enter): ")
    p_min = ler_preco("Preço mínimo (ou Enter): ")
    p_max = ler_preco("Preço máximo (ou Enter): ")

    resultados = filtrar(livros, qualgenero, qualautor, quetitulo, p_max, p_min)

    if len(resultados) == 0:
        print("Livro nao encontrado")
        return None
    
    for l in resultados:
        print(l["codigo"], l["titulo"], l["genero"], l["preco"], l["stock"], sep=" | ") 
        # retorna os livros de acordo com a preferência do utilizador


def adicionar(livros, carrinho):
    codigo = input("Código do livro: ")
    qtd = input("Quantidade: ")
    msg_erro = add_carrinho(carrinho, livros, codigo, qtd)
    if msg_erro is not None:
        print(msg_erro) 
    else:
        print("Livro adicionado ao carrinho")


def remover(livros, carrinho):
    codigo = input("Código do livro: ")
    qtd = input("Quantidade: ")
    msg_erro = rem_carrinho(carrinho, livros, codigo, qtd)
    if msg_erro is not None:
        print(msg_erro)
    else:
        print("Livro removido do carrinho")


def mostrar_carrinho(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("Sem itens no carrinho")
        return None

    for item in carrinho:
        for l in livros:
            if l["codigo"] == item["codigo"]:
                print(l["titulo"], item["quantidade"], l["preco"], sep=" | ")
                break # termina a pesquisa do livro no catalogo quando o encontrar

    sub, tot = total(livros, carrinho, promo)
    print("Total sem desconto:", round(sub, 2), "€")
    print("Total a pagar:", round(tot, 2), "€")


def pagar(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("Sem itens no carrinho")
        return None

    print(fatura(livros, carrinho, promo))
    finalizar(livros, carrinho)


def menu_comprar(livros, carrinho, promo):
    while True:
        print("\n1 - Adicionar / 2 - Remover / 3 - Ver carrinho / 4 - Pagar / 5 - Voltar")
        escolha = input("Opção: ")
        if escolha == "1":
            adicionar(livros, carrinho)
        elif escolha == "2":
            remover(livros, carrinho)
        elif escolha == "3":
            mostrar_carrinho(livros, carrinho, promo)
        elif escolha == "4":
            pagar(livros, carrinho, promo)
        elif escolha == "5":
            return None
        else:
            print("Opção inválida")


def menu(livros, carrinho, promo):
    while True:
        print("\n1 - Consultar livros / 2 - Comprar / 3 - Sair")
        escolha = input("Opção: ")
        if escolha == "1":
            consultar_livros(livros)
        elif escolha == "2":
            menu_comprar(livros, carrinho, promo)
        elif escolha == "3":
            break
        else:
            print("Opção inválida")