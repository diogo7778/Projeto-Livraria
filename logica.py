# Funcoes que tratam dos ficheiros: livros.txt, promocoes.txt e o guardar do stock.
# Regra deste ficheiro: nao imprime nada e nao pede input nenhum.

def carregar_livros(nome_arquivo):
    livros = []
    with open(nome_arquivo, "r", encoding="utf-8") as file:
        linhas = file.readlines()  # lista com as linhas do ficheiro
    for i in range(1, len(linhas)):  # a linha 0 e o cabecalho
        campos = linhas[i].strip().split(";")  # divisao dos campos
        livro = {"codigo": campos[0], "titulo": campos[1], "autor": campos[2],
                 "genero": campos[3], "preço": float(campos[4]), "stock": int(campos[5])}
        livros.append(livro)

    return livros


def carregar_promocoes(nome_ficheiro):
    promocoes = {}   # genero -> percentagem de desconto

    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as file:
            linhas = file.readlines()
    except OSError:
        return promocoes  # sem ficheiro de promocoes fica tudo sem desconto

    for i in range(1, len(linhas)):  # a linha 0 e o cabecalho
        campos = linhas[i].strip().split(";")
        if len(campos) != 2:
            continue  # linha estragada, passa a seguinte

        genero = campos[0].strip().lower()
        try:
            desconto = float(campos[1])
        except ValueError:
            continue

        if genero != "" and 0 <= desconto <= 100:
            promocoes[genero] = desconto

    return promocoes


def guardar_livros(nome_ficheiro, livros):
    try:
        with open(nome_ficheiro, "w", encoding="utf-8") as file:
            file.write("codigo;titulo;autor;genero;preco;stock\n")  # cabecalho
            for livro in livros:
                linha = f"{livro['codigo']};{livro['titulo']};{livro['autor']};"
                linha += f"{livro['genero']};{livro['preço']:.2f};{livro['stock']}\n"
                file.write(linha)
        return None

    except OSError:
        return "Erro ao guardar o ficheiro"


def filtrar_livros(livros, genero="", autor="", titulo="", preco_max=None, preco_min=None):
    resultado = []
    for livro in livros:
        passa = True    # assumimos que o livro passa nos filtros 

        if genero != "" and genero.lower() != livro["genero"].lower():
            passa = False
        if autor != "" and autor.lower() not in livro["autor"].lower():
            passa = False
        if titulo != "" and titulo.lower() not in livro["titulo"].lower():
            passa = False
        if preco_max is not None and livro["preço"] > preco_max:
            passa = False
        if preco_min is not None and livro["preço"] < preco_min:
            passa = False

        if passa:
            resultado.append(livro)
    return resultado
