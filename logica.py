def carregar_livros(f_origem):
    lista_catalogo = []
    ficheiro = open(f_origem, "r", encoding="utf-8")
    todas_linhas = ficheiro.readlines()
    ficheiro.close()
    
    indice = 1
    while indice < len(todas_linhas):
        elementos = todas_linhas[indice].strip().split(";")
        um_livro = {
            "codigo": elementos[0],
            "titulo": elementos[1],
            "autor": elementos[2],
            "genero": elementos[3],
            "preco": float(elementos[4]),
            "stock": int(elementos[5])
        }
        lista_catalogo.append(um_livro)
        indice += 1
    return lista_catalogo


def filtrar_livros(livros, genero="", autor="", titulo="", preco_max=None, preco_min=None):
    encontrados = []
    for livro_atual in livros:
        passou = True
        if genero != "" and genero.lower() != livro_atual["genero"].lower():
            passou = False
        if autor != "" and autor.lower() not in livro_atual["autor"].lower():
            passou = False
        if titulo != "" and titulo.lower() not in livro_atual["titulo"].lower():
            passou = False
        if preco_max is not None and livro_atual["preco"] > preco_max:
            passou = False
        if preco_min is not None and livro_atual["preco"] < preco_min:
            passou = False
        
        if passou:
            encontrados.append(livro_atual)
    return encontrados


def carregar_promocoes(f_promo):
    tabela_descontos = {}
    try:
        f = open(f_promo, "r", encoding="utf-8")
        linhas_p = f.readlines()
        f.close()
    except:
        return tabela_descontos

    i = 1
    while i < len(linhas_p):
        campos = linhas_p[i].strip().split(";")
        if len(campos) == 2:
            g = campos[0].strip().lower()
            try:
                val = float(campos[1])
                if 0 <= val <= 100:
                    tabela_descontos[g] = val
            except ValueError:
                pass
        i += 1
    return tabela_descontos


def guardar_livros(f_destino, livros):
    try:
        f = open(f_destino, "w", encoding="utf-8")
        f.write("codigo;titulo;autor;genero;preco;stock\n")
        for x in livros:
            linha_texto = f"{x['codigo']};{x['titulo']};{x['autor']};{x['genero']};{x['preco']:.2f};{x['stock']}\n"
            f.write(linha_texto)
        f.close()
        return None
    except:
        return "Erro ao guardar o ficheiro"