# Funcoes que tratam dos ficheiros: livros, promocoes e o guardar do stock.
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


def carregar_promocoes(nome_ficheiro):  # Recebe o nome do ficheiro de promoções

    promocoes = {}  # Criar um dicionário vazio

    try:  # Tentar abrir e ler o ficheiro

        with open(nome_ficheiro, "r", encoding="utf-8") as file:  

            linhas = file.readlines()  

    except OSError:  

        return promocoes  # Dicionário vazio caso dê erro

    for i in range(1, len(linhas)):  # Percorrer as linhas, ignorando o cabeçalho

        campos = linhas[i].strip().split(";")  

        if len(campos) != 2:  # Verificar se existem exatamente dois campos

            continue  # Passar à seguinte

        genero = campos[0].strip().lower()  

        try:  # Tentar converter o desconto num número decimal

            desconto = float(campos[1])  

        except ValueError: 

            continue  # Ignorar a linha e passar à seguinte

        if genero != "" and 0 <= desconto <= 100:  

            promocoes[genero] = desconto  # Adicionar o género e o desconto ao dicionário

    return promocoes  # Devolver o dicionário com todas as promoções válidas

# Verificar se existe uma promoção para o género literário e devolver o preço final com o desconto aplicado.


def guardar_livros(nome_ficheiro, livros):

    try:  # Tentar guardar os livros no ficheiro

        with open(nome_ficheiro, "w", encoding="utf-8") as file:

            file.write("codigo;titulo;autor;genero;preco;stock\n")  # Escreve o cabeçalho

            for livro in livros:  

                linha = f"{livro['codigo']};{livro['titulo']};{livro['autor']};{livro['genero']};{livro['preço']:.2f};{livro['stock']}\n"

                file.write(linha)  # Escrever os dados do livro no ficheiro

        return None 

    except OSError:  # Há algum erro de escrita ? 

        return "Erro ao guardar o ficheiro"     # Vai aparecer o stock alterado na nova versao do ficheiro .txt
