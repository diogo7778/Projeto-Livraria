def adicionar_ao_carrinho(carrinho, livros, codigo, qtd):
    try:
        quantidade = int(qtd)
    except:
        return "Quantidade invalida"

    if quantidade <= 0:
        return "Quantidade invalida"

    livro_encontrado = None
    for item in livros:
        if item["codigo"].upper() == codigo.upper():
            livro_encontrado = item
            break

    if livro_encontrado is None:
        return "Codigo nao encontrado"

    registo = None
    for item_carrinho in carrinho:
        if item_carrinho["codigo"] == livro_encontrado["codigo"]:
            registo = item_carrinho
            break

    qtd_atual = 0 if registo is None else registo["quantidade"]
    soma = qtd_atual + quantidade

    if soma > livro_encontrado["stock"]:
        return "Stock insuficiente"

    if registo is None:
        carrinho.append({"codigo": livro_encontrado["codigo"], "quantidade": soma})
    else:
        registo["quantidade"] = soma

    return None


def remover_do_carrinho(carrinho, livros, cod, qtd):
    try:
        quantidade = int(qtd)
    except:
        return "Quantidade invalida"

    if quantidade <= 0:
        return "Quantidade invalida"

    livro_encontrado = None
    for item in livros:
        if item["codigo"].upper() == cod.upper():
            livro_encontrado = item
            break

    if livro_encontrado is None:
        return "Codigo nao encontrado"

    registo = None
    for item_carrinho in carrinho:
        if item_carrinho["codigo"] == livro_encontrado["codigo"]:
            registo = item_carrinho
            break

    q_existente = 0 if registo is None else registo["quantidade"]

    if q_existente == 0:
        return "Livro nao esta no carrinho"

    if quantidade > q_existente:
        return "Quantidade a remover maior que a existente no carrinho"

    if quantidade == q_existente:
        carrinho.remove(registo)
    else:
        registo["quantidade"] -= quantidade

    return None


def preco_com_desconto(livro, promo):
    genero_do_livro = livro["genero"].lower()
    p_base = livro["preco"]
    desc = promo.get(genero_do_livro, 0)
    preco_final = p_base * (1 - desc / 100)

    return round(preco_final, 2)


def total_carrinho(livros, carrinho, promo):
    subtotal = 0
    total = 0

    for item_carrinho in carrinho:
        codigo_livro = item_carrinho["codigo"]
        num_livros = item_carrinho["quantidade"]

        for l in livros:
            if l["codigo"] == codigo_livro:
                subtotal += l["preco"] * num_livros
                total += preco_com_desconto(l, promo) * num_livros
                break

    return round(subtotal, 2), round(total, 2)