def adicionar_ao_carrinho(carrinho, livros, codigo, quantidade):
    try:
        qtd = int(quantidade)
    except:
        return "Quantidade invalida"
    
    if qtd <= 0:
        return "Quantidade invalida"

    livro_encontrado = None
    for l in livros:
        if l["codigo"].upper() == codigo.upper():
            livro_encontrado = l
            break
            
    if livro_encontrado is None:
        return "Codigo nao encontrado"

    item_carrinho = None
    for item in carrinho:
        if item["codigo"] == livro_encontrado["codigo"]:
            item_carrinho = item
            break

    atual = 0 if item_carrinho is None else item_carrinho["quantidade"]
    total_pedido = atual + qtd
    
    if total_pedido > livro_encontrado["stock"]:
        return "Stock insuficiente"

    if item_carrinho is None:
        carrinho.append({"codigo": livro_encontrado["codigo"], "quantidade": total_pedido})
    else:
        item_carrinho["quantidade"] = total_pedido

    return None


def remover_do_carrinho(carrinho, livros, codigo, quantidade):
    try:
        qtd = int(quantidade)
    except:
        return "Quantidade invalida"
        
    if qtd <= 0:
        return "Quantidade invalida"

    livro_encontrado = None
    for l in livros:
        if l["codigo"].upper() == codigo.upper():
            livro_encontrado = l
            break
            
    if livro_encontrado is None:
        return "Codigo nao encontrado"

    item_carrinho = None
    for item in carrinho:
        if item["codigo"] == livro_encontrado["codigo"]:
            item_carrinho = item
            break

    q_atual = 0 if item_carrinho is None else item_carrinho["quantidade"]
    if q_atual == 0:
        return "Livro nao esta no carrinho"
        
    if qtd > q_atual:
        return "Quantidade a remover maior que a existente no carrinho"

    if qtd == q_atual:
        carrinho.remove(item_carrinho)
    else:
        item_carrinho["quantidade"] -= qtd
        
    return None


def preco_com_desconto(livro, promo):
    genero = livro["genero"].lower()
    preco = livro["preco"]
    desconto = promo.get(genero, 0)
    final = preco * (1 - desconto / 100)
    return round(final, 2)


def total_carrinho(livros, carrinho, promo):
    sub = 0
    pagar = 0
    
    for item in carrinho:
        cod = item["codigo"]
        q = item["quantidade"]
        for l in livros:
            if l["codigo"] == cod:
                sub += l["preco"] * q
                pagar += preco_com_desconto(l, promo) * q
                break
                
    return round(sub, 2), round(pagar, 2)