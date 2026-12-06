from carrinho import preco_desconto, total
import datetime

def fatura(livros, carrinho, promo):
    texto = "Livraria de FP \nFatura\n"

    generos = []
    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                g = livro["genero"]
                if g not in generos:
                    generos.append(g) # se o genero do livro ainda nao estiver na lista de generos, adiciona-o
                break

    # INTERFACE 
    texto += "\n" + "-" * 100 + "\n"
    texto += f"{'Livro / Autor':<60}{'Qtd':>5}{'P.Unid':>12}{'Desc':>10}{'Total':>13}\n"
    texto += "-" * 100 + "\n"

    for g in generos:
        texto += f"\n{g.capitalize()}\n" #o capitalize coloca a primeira letra do genero em maiuscula
        for item in carrinho:
            for livro in livros:
                if livro["codigo"] == item["codigo"] and livro["genero"] == g:
                    qtd = item["quantidade"]
                    preco = livro["preco"]
                    desc = promo.get(g.lower(), 0)
                    p_final = preco_desconto(livro, promo)
                    total_linha = p_final * qtd

                    texto += f"{livro['titulo']:<60}"
                    texto += f"{qtd:>5}"
                    texto += f"{preco:>11.2f}€"
                    texto += f"{desc:>9g}%" # o g remove os zeros á direita do numero
                    texto += f"{total_linha:>12.2f}€\n"
                    texto += f"{livro['autor']}\n"
                    break

    total_artigos = 0
    for item in carrinho:
        total_artigos += item["quantidade"]

    subtotal, pagar = total(livros, carrinho, promo) # vai buscar o subtotal e o total a pagar com desconto importados do carrinho.py
    desconto_total = subtotal - pagar

    texto += "\n" + "-" * 100 + "\n"
    texto += f"Número de artigos: {total_artigos}\n"
    texto += f"Total sem desconto: {subtotal:.2f} €\n"
    texto += f"Desconto: {desconto_total:.2f} €\n"
    texto += "-" * 100 + "\n"
    texto += f"Total: {pagar:.2f} €\n"
    texto += "-" * 100 + "\n\nObrigado por nos escolher, volte sempre!\n"
    return texto

def guardar_fatura(nome, texto):
    try:
        with open(nome + f" ({datetime.datetime.now().strftime('%d-%m-%Y_%H-%M-%S')}).txt", "w", encoding="utf-8") as f:
            f.write(texto)
        return True

    except OSError: 
        return "Erro ao guardar a fatura"

def finalizar(livros, carrinho):
    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                livro["stock"] -= item["quantidade"] # tira do stock o que foi comprado
                break
    carrinho.clear() 