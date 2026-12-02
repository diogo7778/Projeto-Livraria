# Funcoes que tratam do carrinho de compras.
# Devolve None quando corre bem, ou uma mensagem de erro.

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
        
    genero = livro["genero"].lower()    

    preco = livro["preço"]              

    desconto = promo.get(genero, 0)     # procura o desconto correspondente a cada livro.  

    preco_final = preco * (1 - desconto / 100) 

    return round(preco_final, 2)    


# calcular o preço total de todos os livros que estão no carrinho de compras, antes e depois de aplicar os descontos.


def total_carrinho(livros, carrinho, promo):

    # Inicializar as variaveis com 0 para depois acumular

    subtotal = 0
    total_a_pagar = 0
    quantidades = {}
    for linha in carrinho:
        quantidades[linha["codigo"]] = linha["quantidade"]

    for livro in livros:    

        codigo = livro["codigo"]

        if codigo in quantidades:  # Verificar se o livro está no carrinho
            qtd = quantidades[codigo]  

            subtotal += livro["preço"] * qtd

            total_a_pagar += preco_com_desconto(livro, promo) * qtd

    return round(subtotal, 2), round(total_a_pagar, 2)
