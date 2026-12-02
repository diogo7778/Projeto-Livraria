# Funcoes que tratam do carrinho de compras: adicionar, remover e calcular os totais.
# As funcoes de adicionar e remover devolvem None quando corre bem, ou uma mensagem de erro.

def adicionar_ao_carrinho(carrinho, livros, codigo, quantidade):
    # a quantidade tem de ser um numero inteiro maior que zero
    try:
        quantidade = int(quantidade)
    except (ValueError, TypeError):
        return "Quantidade invalida"
    if quantidade <= 0:
        return "Quantidade invalida"

    # procurar o livro no catalogo
    livro = None
    for item in livros:
        if item["codigo"].upper() == codigo.upper():
            livro = item
            break
    if livro is None:
        return "Codigo nao encontrado"

    # procurar o livro no carrinho (None se ainda nao la estiver)
    linha = None
    for item in carrinho:
        if item["codigo"] == livro["codigo"]:
            linha = item
            break

    # quantidade que vai ficar no carrinho depois de somar
    ja_no_carrinho = 0 if linha is None else linha["quantidade"] # 0 se nao tiver, se nao pega a que já existe
    total = ja_no_carrinho + quantidade
    if total > livro["stock"]:
        return "Stock insuficiente"

    # guardar: linha nova, ou somar a que ja existe
    if linha is None:
        carrinho.append({"codigo": livro["codigo"], "quantidade": total})
    else:
        linha["quantidade"] = total

    return None


def remover_do_carrinho(carrinho, livros, codigo, quantidade):
    # a quantidade tem de ser um numero inteiro maior que zero
    try:
        quantidade = int(quantidade)
    except (ValueError, TypeError):
        return "Quantidade invalida"
    if quantidade <= 0:
        return "Quantidade invalida"

    # procurar o livro no catalogo
    livro = None
    for item in livros:
        if item["codigo"].upper() == codigo.upper():
            livro = item
            break
    if livro is None:
        return "Codigo nao encontrado"

    # procurar o livro no carrinho
    linha = None
    for item in carrinho:
        if item["codigo"] == livro["codigo"]:
            linha = item
            break

    qtd_existente = linha["quantidade"] if linha is not None else 0
    if qtd_existente == 0:
        return "Livro nao esta no carrinho"

    if quantidade > qtd_existente:
        return "Quantidade a remover maior que a existente no carrinho"

    if quantidade == qtd_existente:
        carrinho.remove(linha)
        return None
    else:
        linha["quantidade"] -= quantidade
        return None


def preco_com_desconto(livro, promo):
    # o desconto depende do genero do livro
    desconto = promo.get(livro["genero"].lower(), 0)
    return round(livro["preço"] * (1 - desconto / 100), 2)


def total_carrinho(livros, carrinho, promo):
    # quantidades por codigo, para so somar os livros que estao no carrinho
    quantidades = {}
    for linha in carrinho:
        quantidades[linha["codigo"]] = linha["quantidade"]

    subtotal = 0
    total_a_pagar = 0
    for livro in livros:
        qtd = quantidades.get(livro["codigo"], 0)
        subtotal += livro["preço"] * qtd
        total_a_pagar += preco_com_desconto(livro, promo) * qtd

    return round(subtotal, 2), round(total_a_pagar, 2)
