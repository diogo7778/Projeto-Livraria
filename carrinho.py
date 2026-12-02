def adicionar_ao_carrinho(carrinho, livros, cod, qtd_str):
    try:
        q = int(qtd_str)
    except:
        return "Quantidade invalida"
    
    if q <= 0:
        return "Quantidade invalida"

    alvo = None
    for item in livros:
        if item["codigo"].upper() == cod.upper():
            alvo = item
            break
            
    if alvo is None:
        return "Codigo nao encontrado"

    reg = None
    for c in carrinho:
        if c["codigo"] == alvo["codigo"]:
            reg = c
            break

    qtd_atual = 0 if reg is None else reg["quantidade"]
    soma = qtd_atual + q
    
    if soma > alvo["stock"]:
        return "Stock insuficiente"

    if reg is None:
        carrinho.append({"codigo": alvo["codigo"], "quantidade": soma})
    else:
        reg["quantidade"] = soma

    return None


def remover_do_carrinho(carrinho, livros, cod, qtd_str):
    try:
        q = int(qtd_str)
    except:
        return "Quantidade invalida"
        
    if q <= 0:
        return "Quantidade invalida"

    alvo = None
    for item in livros:
        if item["codigo"].upper() == cod.upper():
            alvo = item
            break
            
    if alvo is None:
        return "Codigo nao encontrado"

    reg = None
    for c in carrinho:
        if c["codigo"] == alvo["codigo"]:
            reg = c
            break

    q_existente = 0 if reg is None else reg["quantidade"]
    if q_existente == 0:
        return "Livro nao esta no carrinho"
        
    if q > q_existente:
        return "Quantidade a remover maior que a existente no carrinho"

    if q == q_existente:
        carrinho.remove(reg)
    else:
        reg["quantidade"] -= q
        
    return None


def preco_com_desconto(livro, promo):
    genero_livro = livro["genero"].lower()
    p_base = livro["preco"]
    d = promo.get(genero_livro, 0)
    preco_final = p_base * (1 - d / 100)
    return round(preco_final, 2)


def total_carrinho(livros, carrinho, promo):
    subtotal = 0
    total_pagar = 0
    
    for c in carrinho:
        codigo_livro = c["codigo"]
        quantidade = c["quantidade"]
        for l in livros:
            if l["codigo"] == codigo_livro:
                subtotal += l["preco"] * quantidade
                total_pagar += preco_com_desconto(l, promo) * quantidade
                break
                
    return round(subtotal, 2), round(total_pagar, 2)