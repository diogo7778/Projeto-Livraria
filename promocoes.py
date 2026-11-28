# colocar as promoçoes em formato de dicionario;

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

    for livro in livros:    

        codigo = livro["codigo"]

        if codigo in carrinho:  # Verificar se o livro está no carrinho
                                ## Se o código não existir no carrinho, passa para o livro seguinte.

            quantidades = carrinho[codigo]  # valor associado ao código do livro no dicionário.

            subtotal += livro["preço"] * quantidades

            total_a_pagar += preco_com_desconto(livro, promo) * quantidades

    return round(subtotal, 2), round(total_a_pagar, 2)
