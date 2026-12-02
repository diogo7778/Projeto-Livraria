from carrinho import preco_com_desconto, total_carrinho

def fatura(livros, carrinho, promo):
    texto = "LIVRARIA ONLINE\nFatura da compra\n"
    generos = {}

    for item in carrinho:
        cod = item["codigo"]
        q = item["quantidade"]
        for l in livros:
            if l["codigo"] == cod:
                gen = l["genero"]
                desc = promo.get(gen.lower(), 0)
                p_final = preco_com_desconto(l, promo)
                tot = p_final * q

                if gen not in generos:
                    generos[gen] = []
                generos[gen].append({
                    "titulo": l["titulo"],
                    "autor": l["autor"],
                    "quantidade": q,
                    "preco": l["preco"],
                    "desconto": desc,
                    "total": tot
                })
                break

    texto += "\n" + "-" * 100 + "\n"
    texto += f"{'Livro / Autor':<60}{'Qtd.':>5}{'P.Unit.':>12}{'Desc.':>10}{'Total':>13}\n"
    texto += "-" * 100 + "\n"

    for g in generos:
        texto += f"\n{g.upper()}\n"
        for i in generos[g]:
            texto += f"{i['titulo']:<60}"
            texto += f"{i['quantidade']:>5}"
            texto += f"{i['preco']:>11.2f}€"
            texto += f"{i['desconto']:>9g}%"
            texto += f"{i['total']:>12.2f}€\n"
            texto += f"    {i['autor']}\n"

    total_artigos = 0
    for item in carrinho:
        total_artigos += item["quantidade"]

    sub, pagar = total_carrinho(livros, carrinho, promo)
    desconto_total = sub - pagar

    texto += "\n" + "-" * 100 + "\n"
    texto += f"Número de Artigos: {total_artigos}\n"
    texto += f"Subtotal: {sub:.2f} €\n"
    texto += f"Desconto: {desconto_total:.2f} €\n"
    texto += "-" * 100 + "\n"
    texto += f"TOTAL A PAGAR: {pagar:.2f} €\n"
    texto += "-" * 100 + "\n\nObrigado por nos escolher!\nVolte sempre!\n"
    return texto


def acabar_compra(livros, carrinho):
    for item in carrinho:
        cod = item["codigo"]
        q = item["quantidade"]
        for l in livros:
            if l["codigo"] == cod:
                l["stock"] -= q
                break
    carrinho.clear()