# GRUPO: P14H

import sys
from logica import carregar_livros, carregar_promocoes, guardar_livros
from menu import menu

def main():
    ficheiro_dados = sys.argv[1] if len(sys.argv) > 1 else "livros.txt"

    try:
        lista_de_livros = carregar_livros(ficheiro_dados)
    except:
        print("Erro ao abrir o ficheiro de livros.")
        return

    tabela_promos = carregar_promocoes("promocoes.txt")
    carrinho_compras = []

    menu(lista_de_livros, carrinho_compras, tabela_promos)

    erro_gravacao = guardar_livros(ficheiro_dados, lista_de_livros)
    if erro_gravacao is not None:
        print(erro_gravacao)
    else:
        print("Stock atualizado com sucesso.")

if __name__ == "__main__":
    main()