def guardar_livros(nome_ficheiro, livros):

    try:  # Tentar guardar os livros no ficheiro

        with open(nome_ficheiro, "w", encoding="utf-8") as file:

            file.write("codigo;titulo;autor;genero;preco;stock\n")  # Escreve o cabeçalho

            for livro in livros:  

                linha = f"{livro['codigo']};{livro['titulo']};{livro['autor']};{livro['genero']};{livro['preço']:.2f};{livro['stock']}\n"

                file.write(linha)  # Escrever os dados do livro no ficheiro

        return None 

    except OSError:  # Há algum erro de escrita ? 

        return "Erro ao guardar o ficheiro"     # Vai aparecer o stock alterado na nova versao do ficheiro .txt


