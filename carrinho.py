def adicionar(carrinho, livros, codigo, qtd):
    try:
        quantidade = int(qtd)
    except:
        return "Quantidade invalida"

    if quantidade <= 0:
        return "Quantidade invalida"

    livro_encontrado = None 
    for livro in livros:
        if livro["codigo"].upper() == codigo.upper():
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        return "Codigo nao encontrado"

    item_carrinho = None
    for item in carrinho:
        if item["codigo"] == livro_encontrado["codigo"]:
            item_carrinho = item
            break

    qtd_atual = 0 if item_carrinho is None else item_carrinho["quantidade"] # se o livro nao estiver no carrinho a qtd atual é 0, caso contrario vai buscar a quantidade que lá está
    novo_total = qtd_atual + quantidade # o total vai ser o que ja estava no carrinho, mais o que o utilizador quer adicionar

    if novo_total > livro_encontrado["stock"]:
        return "Stock insuficiente"

    if item_carrinho is None:
        carrinho.append({"codigo": livro_encontrado["codigo"], "quantidade": novo_total})
    else:
        item_carrinho["quantidade"] = novo_total # se ja estiver no carrinho, apenas atualiza a quantidade

    return None


def remover(carrinho, livros, codigo, qtd):
    try:
        quantidade = int(qtd)
    except:
        return "Quantidade invalida"

    if quantidade <= 0:
        return "Quantidade invalida"

    livro_encontrado = None
    for livro in livros:
        if livro["codigo"].upper() == codigo.upper():
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        return "Codigo nao encontrado"

    item_carrinho = None
    for item in carrinho:
        if item["codigo"] == livro_encontrado["codigo"]:
            item_carrinho = item
            break

    qtd_atual = 0 if item_carrinho is None else item_carrinho["quantidade"]

    if qtd_atual == 0:
        return "Livro nao esta no carrinho"

    if quantidade > qtd_atual:
        return "Quantidade a remover maior que a existente no carrinho"

    if quantidade == qtd_atual:
        carrinho.remove(item_carrinho) # se a quantidade que se quer remover for igual á que está no carrinho, remove o item do carrinho
    else:
        item_carrinho["quantidade"] -= quantidade # diminui a quantidade

    return None


def preco_desconto(livro, promo):
    genero = livro["genero"].lower()
    preco = livro["preco"]
    desc = promo.get(genero, 0) # caso não exista desconto para o genero, o desconto é 0
    preco_final = preco * (1 - desc / 100)
    return round(preco_final, 2) # arredonda o preço com 2 casas decimais (round <=> :.2f)

def total(livros, carrinho, promo):
    subtotal = 0
    total = 0

    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                qtd = item["quantidade"]
                subtotal += livro["preco"] * qtd                
                total += preco_desconto(livro, promo) * qtd     # subtotal/total, sem e com desconto
                break

    return round(subtotal, 2), round(total, 2)