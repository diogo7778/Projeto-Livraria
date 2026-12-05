# GRUPO: P14H

import sys
from logica import carregar, carregar_promocoes, guardar
from menu import menu

def main():
    ficheiro = sys.argv[1] if len(sys.argv) > 1 else "livros.txt" #permite o uso do programa em diversos ficheiros

    try:
        lista_de_livros = carregar(ficheiro)
    except:
        print("Erro ao abrir o ficheiro")
        return None 

    promocoes = carregar_promocoes("promocoes.txt")
    carrinho = []

    menu(lista_de_livros, carrinho, promocoes)

    erroguardar = guardar(ficheiro, lista_de_livros) # (guardar) -> vai buscar a funcao que guarda o ficheiro
    if erroguardar is not None:
        print(erroguardar) # se nao conseguir guardar mostra o erro
    else:
        print("Stock atualizado.")

if __name__ == "__main__":
    main()