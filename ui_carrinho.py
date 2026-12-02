# Aqui fica a parte da interface do carrinho.

from promocoes import total_carrinho


def mostrar_carrinho(livros, carrinho, promo):
    if len(carrinho) == 0:
        print("O carrinho está vazio")
        return

    # uma linha por livro: título, quantidade e preço unitário
    for linha in carrinho:
        for livro in livros:
            if livro["codigo"] == linha["codigo"]:
                print(livro["titulo"], linha["quantidade"], livro["preço"], sep=" | ")
                break

    subtotal, total = total_carrinho(livros, carrinho, promo)
    print("Subtotal:", round(subtotal, 2), "€")
    print("Total a pagar:", round(total, 2), "€")
