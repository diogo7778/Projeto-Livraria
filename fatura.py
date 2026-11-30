from promocoes import preco_com_desconto, total_carrinho

def fatura(livros, carrinho, promo):
    conteudo_fatura = ""
    conteudo_fatura += "LIVRARIA ONLINE\n"
    conteudo_fatura += "Fatura da compra\n"
    generos = {}    # Agrupa os livros por género

    for item in carrinho:
        
        codigo = item["codigo"]

        quantidades = item["quantidade"]

        for livro in livros:
            
            if livro["codigo"] == codigo:   # Pesquisa o livro 

                titulo = livro["titulo"]

                autor = livro["autor"]

                genero = livro["genero"]

                preco = livro["preço"]

                desconto = promo.get(genero.lower(), 0) # Desconto do livro 

                preco_final = preco_com_desconto(livro, promo)

                total = preco_final * quantidades

                if genero not in generos:   # Verifica se o genero nao existe 
                    generos[genero] = []    # Lista vazia

                generos[genero].append({"titulo": titulo, "autor": autor, "quantidade": quantidades, "preço": preco, "desconto": desconto, "total": total})
                    


                break   # Termina a pesquisa do livro

    conteudo_fatura += "\n" + "-" * 100 + "\n" # Divisória da fatura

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

        codigo = item["codigo"]

        quantidades = item["quantidade"]

        for livro in livros:

            if livro["codigo"] == codigo:

                livro["stock"] = livro["stock"] - quantidades   # Atualiza o stock depois de cada compra 

                break

    carrinho.clear()    # Remove todos os livros do carrinho e prepara-o para uma nova compra.


                



