def carregar_livros(f_nome):
    catalogo = []
    arq = open(f_nome, "r", encoding="utf-8")
    linhas = arq.readlines()
    arq.close()
    
    c = 1
    while c < len(linhas):
        partes = linhas[c].strip().split(";")
        livro = {
            "codigo": partes[0],
            "titulo": partes[1],
            "autor": partes[2],
            "genero": partes[3],
            "preco": float(partes[4]),
            "stock": int(partes[5])
        }
        catalogo.append(livro)
        c += 1
    return catalogo


def filtrar_livros(livros, genero="", autor="", titulo="", preco_max=None, preco_min=None):
    res = []
    for l in livros:
        ok = True
        if genero != "" and genero.lower() != l["genero"].lower():
            ok = False
        if autor != "" and autor.lower() not in l["autor"].lower():
            ok = False
        if titulo != "" and titulo.lower() not in l["titulo"].lower():
            ok = False
        if preco_max is not None and l["preco"] > preco_max:
            ok = False
        if preco_min is not None and l["preco"] < preco_min:
            ok = False
        
        if ok:
            res.append(l)
    return res


def carregar_promocoes(f_promo):
    promo = {}
    try:
        arq = open(f_promo, "r", encoding="utf-8")
        linhas = arq.readlines()
        arq.close()
    except:
        return promo

    c = 1
    while c < len(linhas):
        partes = linhas[c].strip().split(";")
        if len(partes) == 2:
            gen = partes[0].strip().lower()
            try:
                desconto = float(partes[1])
                if 0 <= desconto <= 100:
                    promo[gen] = desconto
            except ValueError:
                pass
        c += 1
    return promo


def guardar_livros(f_nome, livros):
    try:
        arq = open(f_nome, "w", encoding="utf-8")
        arq.write("codigo;titulo;autor;genero;preco;stock\n")
        for l in livros:
            linha = f"{l['codigo']};{l['titulo']};{l['autor']};{l['genero']};{l['preco']:.2f};{l['stock']}\n"
            arq.write(linha)
        arq.close()
        return None
    except:
        return "Erro ao guardar o ficheiro"