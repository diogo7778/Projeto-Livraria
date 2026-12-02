from carrinho import preco_com_desconto, total_carrinho

def fatura(livros, carrinho, promo):
    doc_fatura = "LIVRARIA ONLINE\nFatura da compra\n"
    mapa_generos = {}

    for c in carrinho:
        cod = c["codigo"]
        q = c["quantidade"]
        for l in livros:
            if l["codigo"] == cod:
                g = l["genero"]
                desconto_aplicado = promo.get(g.lower(), 0)
                p_unit = preco_com_desconto(l, promo)
                valor_total = p_unit * q

                if g not in mapa_generos:
                    mapa_generos[g] = []
                mapa_generos[g].append({
                    "titulo": l["titulo"],
                    "autor": l["autor"],
                    "quantidade": q,
                    "preco": l["preco"],
                    "desconto": desconto_aplicado,
                    "total": valor_total
                })
                break

    doc_fatura += "\n" + "-" * 100 + "\n"
    doc_fatura += f"{'Livro / Autor':<60}{'Qtd.':>5}{'P.Unit.':>12}{'Desc.':>10}{'Total':>13}\n"
    doc_fatura += "-" * 100 + "\n"

    for g in mapa_generos:
        doc_fatura += f"\n{g.upper()}\n"
        for obj in mapa_generos[g]:
            doc_fatura += f"{obj['titulo']:<60}"
            doc_fatura += f"{obj['quantidade']:>5}"
            doc_fatura += f"{obj['preco']:>11.2f}€"
            doc_fatura += f"{obj['desconto']:>9g}%"
            doc_fatura += f"{obj['total']:>12.2f}€\n"
            doc_fatura += f"    {obj['autor']}\n"

    soma_artigos = 0
    for c in carrinho:
        soma_artigos += c["quantidade"]

    sub, pagar = total_carrinho(livros, carrinho, promo)
    total_descontos = sub - pagar

    doc_fatura += "\n" + "-" * 100 + "\n"
    doc_fatura += f"Número de Artigos: {soma_artigos}\n"
    doc_fatura += f"Subtotal: {sub:.2f} €\n"
    doc_fatura += f"Desconto: {total_descontos:.2f} €\n"
    doc_fatura += "-" * 100 + "\n"
    doc_fatura += f"TOTAL A PAGAR: {pagar:.2f} €\n"
    doc_fatura += "-" * 100 + "\n\nObrigado por nos escolher!\nVolte sempre!\n"
    return doc_fatura


def acabar_compra(livros, carrinho):
    for c in carrinho:
        cod = c["codigo"]
        q = c["quantidade"]
        for l in livros:
            if l["codigo"] == cod:
                l["stock"] -= q
                break
    carrinho.clear()