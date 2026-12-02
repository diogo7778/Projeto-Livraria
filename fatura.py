# Fatura da compra e fim da compra (stock atualizado e carrinho vazio).

from carrinho import preco_com_desconto, total_carrinho


def fatura(livros, carrinho, promo):
    conteudo_fatura = "LIVRARIA ONLINE\n"
    conteudo_fatura += "Fatura da compra\n"

    generos = {}    # agrupa os livros do carrinho por género
    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                desconto = promo.get(livro["genero"].lower(), 0)
                preco_final = preco_com_desconto(livro, promo)

                if livro["genero"] not in generos:
                    generos[livro["genero"]] = []   # lista vazia para este género

                generos[livro["genero"]].append({
                    "titulo": livro["titulo"],
                    "autor": livro["autor"],
                    "quantidade": item["quantidade"],
                    "preço": livro["preço"],
                    "desconto": desconto,
                    "total": preco_final * item["quantidade"],
                })
                break   # já encontrámos o livro, não vale a pena continuar a procurar

    conteudo_fatura += "\n" + "-" * 100 + "\n"  # divisória da fatura
    conteudo_fatura += f"{'Livro / Autor':<60}{'Qtd.':>5}{'P.Unit.':>12}{'Desc.':>10}{'Total':>13}\n"
    conteudo_fatura += "-" * 100 + "\n"

    for genero in generos:
        conteudo_fatura += f"\n{genero.upper()}\n"
        for livro in generos[genero]:
            conteudo_fatura += f"{livro['titulo']:<60}"
            conteudo_fatura += f"{livro['quantidade']:>5}"
            conteudo_fatura += f"{livro['preço']:>11.2f}€"
            conteudo_fatura += f"{livro['desconto']:>9g}%"
            conteudo_fatura += f"{livro['total']:>12.2f}€\n"
            conteudo_fatura += f"    {livro['autor']}\n"

    total_artigos = 0
    for item in carrinho:
        total_artigos += item["quantidade"]

    subtotal, total_a_pagar = total_carrinho(livros, carrinho, promo)
    total_desconto = subtotal - total_a_pagar

    conteudo_fatura += "\n" + "-" * 100 + "\n"
    conteudo_fatura += f"Número de Artigos: {total_artigos}\n"
    conteudo_fatura += f"Subtotal: {subtotal:.2f} €\n"
    conteudo_fatura += f"Desconto: {total_desconto:.2f} €\n"
    conteudo_fatura += "-" * 100 + "\n"
    conteudo_fatura += f"TOTAL A PAGAR: {total_a_pagar:.2f} €\n"
    conteudo_fatura += "-" * 100 + "\n"
    conteudo_fatura += "\nObrigado por nos escolher!\n"
    conteudo_fatura += "Volte sempre!\n"

    return conteudo_fatura


def acabar_compra(livros, carrinho):
    for item in carrinho:
        for livro in livros:
            if livro["codigo"] == item["codigo"]:
                livro["stock"] = livro["stock"] - item["quantidade"]   # desconta o que foi comprado
                break

    carrinho.clear()    # carrinho vazio para a próxima compra
