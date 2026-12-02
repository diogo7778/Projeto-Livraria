# GRUPO: P14H

import sys

from logica import carregar_livros, carregar_promocoes, guardar_livros
from menu import menu


def main():
    nome = sys.argv[1] if len(sys.argv) > 1 else "livros.txt"

    try:
        livros = carregar_livros(nome)

    except OSError:
        print("Erro ao abrir o ficheiro de livros.")

        return

    except (ValueError, IndexError):
        print("Erro no formato do ficheiro de livros.")

        return

    promo = carregar_promocoes("promocoes.txt")

    carrinho = []

    menu(livros, carrinho, promo)

    erro = guardar_livros(nome, livros)

    if erro is not None:
        print(erro)

    else:
        print("Stock atualizado com sucesso.")


if __name__ == "__main__":
    main()
