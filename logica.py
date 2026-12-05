def carregar(f_origem):
    catalogo = []
    with open(f_origem, "r", encoding="utf-8") as file:
        linha = file.readlines()

    indice = 1 # ignora a 1ª linha do livros.txt 
    while indice < len(linha): # evitar contar as linhas vazias no final do ficheiro
        elementos = linha[indice].strip().split(";")
        cada_livro = {"codigo": elementos[0], "titulo": elementos[1], "autor": elementos[2], "genero": elementos[3], "preco": float(elementos[4]), "stock": int(elementos[5])}
        catalogo.append(cada_livro)
        indice += 1
    return catalogo


def filtrar(livros, genero="", autor="", titulo="", preco_max=None, preco_min=None):
    encontrados = []
    for livro_atual in livros:
        passou = True #só fica false se algum dos filtros não for cumprido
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


def carregar_promocoes(file_promo):
    tabela_descontos = {}
    try:
        with open(file_promo, "r", encoding="utf-8") as f:
            linhas = f.readlines()

    except:
        return tabela_descontos

    i = 1
    while i < len(linhas):
        campos = linhas[i].strip().split(";")
        if len(campos) == 2:
            g = campos[0].strip().lower() # o genero é o primeiro campo do ficheiro das promocoes
            try:
                descnt = float(campos[1]) 
                if 0 <= descnt <= 100:
                    tabela_descontos[g] = descnt
            except ValueError:
                pass
        i += 1
    return tabela_descontos


def guardar(file_destino, livros):
    try:
        with open(file_destino, "w", encoding="utf-8") as f:
            f.write("codigo;titulo;autor;genero;preco;stock\n") # cabeçalho
            for livro in livros:
                f.write(f"{livro['codigo']};{livro['titulo']};{livro['autor']};{livro['genero']};{livro['preco']:.2f};{livro['stock']}\n")
        return None
    except:
        return "Erro ao guardar o ficheiro"