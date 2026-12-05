# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P14H  (Preenche aqui o nome do grupo (tipo P17X))


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

(Coloque aqui instruções que sejam necessárias para se poder correr o programa
sem problemas.  Por exemplo, para instalar módulos opcionais requeridos.)

É necessário ter o Python 3 instalado. Ter em conta que todos os ficheiros deste programa incluindo os ficheiros livros.txt e promocoes.txt devem estar na mesma pasta.


## Executar o programa

(Coloque aqui instruções para executar o programa, exemplos de linhas de
comando, descrição dos argumentos, etc.)

Abrir o terminal na pasta do projeto e executar: python3 prog.py; 
Este programa utiliza o ficheiro livros.txt, mas tambem é possivel usar outro ficheiro de livros txt que tenha o mesmo formato. 
O menu principal permite consultar os livros, comprar o livro e sair do programa. 
Ao escolher a opçao Comprar, é apresentado um outro menu que adiciona ou remove livros, faz a consulta do carrinho e efetua o pagamento. 
Ao sair deste menu, o stock é guardado no ficheiro de livros utilizado. 


## Funcionalidades base

(Para cada funcionalidade pedida no enunciado, indique se foi implementada
completa ou parcialmente, e pode acrescentar outras informações relevantes.)

Leitura de dados, Consulta dos livros, adiçao ao carrinho, consulta do carrinho, promoções, pagamento e faturação,
gravação de stock, interface e robustez implementada e apresenta os menus no terminal e trata de vários erros, como códigos inexistentes, 
quantidades invalidas, stock insuficiente e erros de abertura de ficheiros. 
O preço de pesquisa inválido apresenta uma mensagem de erro e é tratado como um filtro nao preenchido. 



## Funcionalidades extra

(Descreva aqui quaisquer funcionalidades ou aspetos extra que tenha
acrescentado no seu trabalho.)

Remoção de livros do carrinho antes de fazer o pagamento;
Várias combinaçoes de pesquisa de livros; 
Pesquisa por título e autor sem ser preciso pesquisar o nome completo;
Apresentaçao do total sem desconto, e do valor a pagar com desconto no carrinho.


## Casos de teste

(Coloque aqui sugestões de casos de teste, que entenda serem relevantes para
demonstrar a correção e robustez e funcionalidades do seu programa.)

- Teste de Consultar livros
Consultar todos os livros, nao preenchendo nada -> espera-se que o resultado seja apresentaçao de todos os livros do catálogo

- Teste de Filtrar livros
Pesquisa por género Romance ou pelo autor José Saramago -> espera-se que o resultado seja apresentaçao apenas dos livros de acordo com a opção escolhida

- Teste de Compra e Aplicaçao de descontos
Adiciona 2 exemplares do livro L001 e 1 exemplar do livro L013, consulta o carrinho e paga;
Espera-se que o resultado seja:
    Total sem desconto: 64,70 €
    Desconto: 2,98 €
    Total a pagar: 61,72 €
A fatura tem de apresentar os livros por género. 

- Teste da Validaçao dos dados
Introduza um código que nao existe, uma quantidade zero, negativa ou que nao seja numérica, ou uma quantidade superior à do stock disponível:
    Espera-se que o resultado apresente uma mensagem de erro correspondente, sem adicionar o livro ao carrinho

- Teste de Remoçao de livros do carrinho 
Adicione 2 exemplares de um livro e remova 1 deles:
    Espera-se que no resultado permaneça apenas 1 exemplaar no carrinho, remove o último e deve retirar o livro do carrinho.

- Teste da Atualizaçao e Gravaçao do stock 
Depois de fazer o teste "Compra e Aplicaçao de descontos", consulte o carrinho, saia normalmente e volte a executar o programa:
    Espera-se que o resultado seja carrinho vazio após o pagamento e stock guardado. Com o stock original, L001 passa de 8 para 6 e L013 passa de 3 para 2.

- Teste do Ficheiro Inexistente
Executar o programa como python3 prog.py com um ficheiro autores.txt:
    Espera-se que o resultado seja uma mensagem de erro e o programa não avança e termina.
