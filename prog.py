# GRUPO: P14H

import sys
from logica import carregar, carregar_promocoes, guardar
from menu import menu

def main():
    ficheiro = sys.argv[1] if len(sys.argv) > 1 else "livros.txt"

    try:
        lista_de_livros = carregar(ficheiro)
    except:
        print("Erro ao abrir o ficheiro")
        return

    promocoes = carregar_promocoes("promocoes.txt")
    carrinho = []

    menu(lista_de_livros, carrinho, promocoes)

    erroguardar = guardar(ficheiro, lista_de_livros)
    if erroguardar is not None:
        print(erroguardar)
    else:
        print("Stock atualizado com sucesso.")

if __name__ == "__main__":
    main()