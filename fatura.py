from carrinho import preco_com_desconto, total_carrinho


def fatura(livros, carrinho, promo):
    texto = "LIVRARIA ONLINE\nFatura da compra\n"

    generos = []
    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                g = livro["genero"]
                if g not in generos:
                    generos.append(g)
                break

    texto += "\n" + "-" * 100 + "\n"
    texto += f"{'Livro / Autor':<60}{'Qtd.':>5}{'P.Unit.':>12}{'Desc.':>10}{'Total':>13}\n"
    texto += "-" * 100 + "\n"

    for g in generos:
        texto += f"\n{g.upper()}\n"
        for item in carrinho:
            for livro in livros:
                if livro["codigo"] == item["codigo"] and livro["genero"] == g:
                    qtd = item["quantidade"]
                    preco = livro["preco"]
                    desc = promo.get(g.lower(), 0)
                    p_final = preco_com_desconto(livro, promo)
                    total_linha = p_final * qtd

                    texto += f"{livro['titulo']:<60}"
                    texto += f"{qtd:>5}"
                    texto += f"{preco:>11.2f}€"
                    texto += f"{desc:>9g}%"
                    texto += f"{total_linha:>12.2f}€\n"
                    texto += f"    {livro['autor']}\n"
                    break

    total_artigos = 0
    for item in carrinho:
        total_artigos += item["quantidade"]

    subtotal, pagar = total_carrinho(livros, carrinho, promo)
    desconto_total = subtotal - pagar

    texto += "\n" + "-" * 100 + "\n"
    texto += f"Número de Artigos: {total_artigos}\n"
    texto += f"Subtotal: {subtotal:.2f} €\n"
    texto += f"Desconto: {desconto_total:.2f} €\n"
    texto += "-" * 100 + "\n"
    texto += f"TOTAL A PAGAR: {pagar:.2f} €\n"
    texto += "-" * 100 + "\n\nObrigado por nos escolher!\nVolte sempre!\n"
    return texto


def acabar_compra(livros, carrinho):
    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                livro["stock"] -= item["quantidade"]
                break
    carrinho.clear()


def adicionar_ao_carrinho(carrinho, livros, codigo, qtd):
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
    novo_total = qtd_atual + quantidade

    if novo_total > livro_encontrado["stock"]:
        return "Stock insuficiente"

    if item_carrinho is None:
        carrinho.append({"codigo": livro_encontrado["codigo"], "quantidade": novo_total})
    else:
        item_carrinho["quantidade"] = novo_total

    return None


def remover_do_carrinho(carrinho, livros, codigo, qtd):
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
        carrinho.remove(item_carrinho)
    else:
        item_carrinho["quantidade"] -= quantidade

    return None


def preco_com_desconto(livro, promo):
    genero = livro["genero"].lower()
    preco = livro["preco"]
    desc = promo.get(genero, 0)
    preco_final = preco * (1 - desc / 100)
    return round(preco_final, 2)


def total_carrinho(livros, carrinho, promo):
    subtotal = 0
    total = 0

    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                qtd = item["quantidade"]
                subtotal += livro["preco"] * qtd
                total += preco_com_desconto(livro, promo) * qtd
                break

    return round(subtotal, 2), round(total, 2)