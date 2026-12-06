from logica import filtrar
from carrinho import adicionar as add_carrinho, remover as rem_carrinho, total
# distinguir os nomes das funções do menu.py e carrinho.py, para não dar conflito
from fatura import fatura, finalizar, guardar_fatura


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
    print("\n" + "-" * 40)
    print("CONSULTAR LIVROS")
    print("-" * 40)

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

    print("\n" + "-" * 80)
    print(f"{'Código':<8}{'Título':<40}{'Género':<18}{'Preço':>8}{'Stock':>6}")
    print("-" * 80)

    for l in resultados:
        print(f"{l['codigo']:<8}{l['titulo']:<40}{l['genero']:<18}{l['preco']:>8.2f}{l['stock']:>6}")
        # retorna os livros de acordo com a preferência do utilizador


def adicionar(livros, carrinho):
    print("\nADICIONAR AO CARRINHO")

    codigo = input("Código do livro: ")
    qtd = input("Quantidade: ")
    msg_erro = add_carrinho(carrinho, livros, codigo, qtd)
    if msg_erro is not None:
        print(msg_erro)
    else:
        print("Livro adicionado ao carrinho")


def remover(livros, carrinho):
    print("\nREMOVER DO CARRINHO")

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

    print("\nCARRINHO DE COMPRAS")
    print("-" * 60)
    print(f"{'Título':<40}{'Quantidade':>10}{'Preço':>10}")
    print("-" * 60)

    for item in carrinho:
        for l in livros:
            if l["codigo"] == item["codigo"]:
                print(f"{l['titulo']:<40}{item['quantidade']:>10}{l['preco']:>10.2f}")
                break # termina a pesquisa do livro no catalogo quando o encontrar

    sub, tot = total(livros, carrinho, promo)

    print("-" * 60)
    print("Total sem desconto:", round(sub, 2), "€")
    print("Total a pagar:", round(tot, 2), "€")


def pagar(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("Sem itens no carrinho")
        return None

    texto = fatura(livros, carrinho, promo)
    print(texto)

    resposta = input("Deseja guardar a fatura? (s/n): ")

    if resposta.lower() == "s":
        nome = input("Ficheiro de destino: ") # o .txt é adicionado na fatura.py automaticamente
        guardar = guardar_fatura(nome, texto)
        if guardar is True:
            print("Fatura guardada com sucesso.")
        else:
            print(guardar) # caso não retorne true, da print do erro
            
    finalizar(livros, carrinho)

    return True


def menu_comprar(livros, carrinho, promo):
    while True:
        print("\n" + "=" * 40)
        print(f"{'MENU DE COMPRAS':^40}")
        print("=" * 40)

        print("1 - Adicionar")
        print("2 - Remover")
        print("3 - Ver carrinho")
        print("4 - Pagar")
        print("5 - Voltar")

        escolha = input("Opção: ")

        if escolha == "1":
            adicionar(livros, carrinho)
        elif escolha == "2":
            remover(livros, carrinho)
        elif escolha == "3":
            mostrar_carrinho(livros, carrinho, promo)
        elif escolha == "4":
            if pagar(livros, carrinho, promo):
                return None # regressa ao menu principal depois da compra
        elif escolha == "5":
            return None
        else:
            print("Opção inválida")


def menu(livros, carrinho, promo):
    while True:
        print("\n" + "=" * 40)
        print(f"{'LIVRARIA DE FP':^40}")
        print("=" * 40)

        print("1 - Consultar livros")
        print("2 - Comprar")
        print("3 - Sair")

        escolha = input("Opção: ")

        if escolha == "1":
            consultar_livros(livros)
        elif escolha == "2":
            menu_comprar(livros, carrinho, promo)
        elif escolha == "3":
            break
        else:
            print("Opção inválida")