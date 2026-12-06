# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P14H


## Informações Gerais

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).

## Instalação

É necessário ter o Python 3 instalado. É essencial que os ficheiros .py do programa, assim como os
ficheiros de texto (livros.txt e promocoes.txt) estejam na mesma pasta.

## Executar o programa

Abrir o terminal na pasta do projeto e executar:
python3 prog.py

Por omissão, o programa usa o ficheiro livros.txt, mas também é possível passar
outro ficheiro de texto com o mesmo formato, usando: python3 prog.py outro_ficheiro.txt

## Funcionalidades base

Implementadas (totalmente):
- Leitura dos dados (catálogo de livros e promoções);
- Consulta e filtragem de livros de acordo com o input do user;
- Adição e consulta do carrinho;
- Aplicação de descontos;
- Pagamento e emissão de fatura;
- Gravação de stock ao finalizar; 
- Interface no terminal. 

Tratamento de erros:
  O programa é capaz de lidar com erros relativos ao input do utilizador e problemas nos ficheiros:
  Códigos inexistentes, quantidades inválidas, stock insuficiente e falhas na
  abertura/gravação de ficheiros.

Assim:
- O menu principal permite consultar livros, entrar no menu de compra ou sair do programa.
- Dentro do menu de compra é possivel adicionar ou remover livros, consultar o carrinho e
  efetuar o pagamento.
- Ao sair do programa pelo menu principal, o stock
  atualizado é guardado no ficheiro de livros.

Optou-se por uma interface no terminal simples e direta,
e assim priorizar a clareza do código, como reage a erros ou inputs inválidos
e garantir controlo total sobre o funcionamento do programa.

## Funcionalidades extra

- Remoção de livros do carrinho antes de fazer o pagamento.
- Combinação de vários filtros na pesquisa de livros (género, autor, título e preço).
- Pesquisa por título e autor sem necessidade de escrever o nome completo.
- Possibilidade de guardar a fatura num ficheiro de texto, com a data e a hora no nome.


## Casos de teste

- Teste de Consultar livros:
  Escolher consultar livros e deixar todos os filtros em branco.
  -> Espera-se que apareçam todos os livros do catálogo.

- Teste de Filtrar livros:
  Pesquisar por género Romance ou pelo autor José Saramago.
  -> Espera-se que apareçam apenas os livros correspondentes ao critério indicado.

- Teste de Compra e Aplicação de descontos:
  Adicionar 2 exemplares de L001 e 1 exemplar de L013, consultar o carrinho e pagar.
  -> Espera-se total sem desconto de 64,70 €, desconto de 2,98 € e total a pagar de 61,72 €, com a fatura organizada por género.

- Teste da Validação dos dados:
  Inserir um código que não existe, quantidade zero, negativa ou não numérica, ou superior ao stock disponível.
  -> Espera-se uma mensagem de erro adequada e o carrinho sem alterações.

- Teste de Remoção de livros do carrinho:
  Adicionar 2 exemplares de um livro e remover 1; depois remover o que falta.
  -> Ao remover 1 fica apenas 1 exemplar no carrinho, e ao remover o último o livro sai do carrinho.

- Teste da Atualização e Gravação do stock:
  Depois da compra e pagamento, confirmar que o carrinho ficou vazio, sair normalmente pelo menu principal e voltar a abrir o programa.
  -> Espera-se o stock atualizado e gravado (com os valores iniciais, L001 passa de 8 para 6 e L013 passa de 3 para 2).

- Teste do Ficheiro Inexistente:
  Correr python3 prog.py autores.txt quando o ficheiro não existe.
  -> Espera-se que mostre mensagem de erro e termine logo sem avançar.