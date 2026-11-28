# ============================================================
#       EXERCÍCIOS - ALGORITMOS PYTHON
# ============================================================
# ÍNDICE
#   A. RESOLVIDOS PARA CONSULTA   - os que valem relembrar
#   B. PENDENTES                  - enunciados do professor sem solução
#   C. PROVA 1                    - questões da Prova
#   D. PADRÕES DE PROVA           - modelos que se repetem
#   E. AGENDA TELEFÔNICA          - primeiro exercício com listas


# ============================================================
#       A. RESOLVIDOS PARA CONSULTA
# ============================================================
"""
# for + range: repetição simples
Lista 1, ex.2 - Peça um nome e imprima-o 10 vezes.
-----
nome = input("Informe o seu nome: ")
for i in range(10):
    print(nome)
"""

"""
# Cálculo com percentual
Lista 1, ex.9 - Dado o valor da hora, o nº de aulas e o % do INSS, calcule salário bruto, desconto e líquido.
-----
valor_hora = float(input("Valor da hora/aula: "))
aulas = int(input("Aulas dadas: "))
inss = float(input("Percentual do INSS: "))
bruto = valor_hora * aulas
desconto = bruto * (inss / 100)
liquido = bruto - desconto
print("Bruto:", bruto, "Desconto:", desconto, "Líquido:", liquido)
"""
"""
# if/else com duas operações
Lista 1, ex.13 - Número positivo: imprima a raiz quadrada. Caso contrário: o quadrado.
-----
numero = float(input("Número: "))
if numero > 0:
    print("Raiz quadrada:", numero ** 0.5)
else:
    print("Quadrado:", numero ** 2)
"""
"""
# Condição com cálculo
Lista 1, ex.14 - O empréstimo só é concedido se a prestação for no máximo 20% do salário.
-----
salario = float(input("Salário: "))
prestacao = float(input("Prestação: "))
if prestacao > salario * 0.20:
    print("Empréstimo não pode ser concedido.")
else:
    print("Empréstimo pode ser concedido.")
"""
"""
# range com limites + par
Lista 1, ex.17 - Imprima os números pares entre dois limites (sem incluir os limites).
-----
inferior = int(input("Limite inferior: "))
superior = int(input("Limite superior: "))
for numero in range(inferior + 1, superior):
    if numero % 2 == 0:
        print(numero)
"""
"""
# Somatório em intervalo
Lista 1, ex.18 - Some todos os inteiros entre dois números (inclusive). Serve também para somar de 1 a 100.
-----
inicial = int(input("Número inicial: "))
final = int(input("Número final: "))
soma = 0
for numero in range(inicial, final + 1):
    soma += numero
print("Somatório:", soma)
"""
"""
# for contado: maior, menor, soma, média
Lista 2, ex.1 - Leia 10 valores e mostre maior, menor, soma e média.
-----
valor = float(input("Valor: "))
maior = menor = soma = valor  # o 1º valor já inicializa tudo
for i in range(9):  # faltam 9 leituras
    valor = float(input("Valor: "))
    if valor > maior:
        maior = valor
    if valor < menor:
        menor = valor
    soma += valor
print("Maior:", maior, "Menor:", menor, "Soma:", soma, "Média:", soma / 10)
"""
"""
# Menu com if/elif/else
Lista 2, ex.3 - Menu: 1, 2 e 3 = 'OPÇÃO EM IMPLEMENTAÇÃO'; 4 = 'JOGO FINALIZADO' e encerra; outro = 'OPÇÃO INEXISTENTE'.
-----
while True:
    print("1 - NOVO JOGO | 2 - CARREGAR | 3 - EXCLUIR | 4 - ABANDONAR")
    opcao = int(input("Opção (1 a 4): "))
    if opcao == 1 or opcao == 2 or opcao == 3:
        print("OPÇÃO EM IMPLEMENTAÇÃO")
    elif opcao == 4:
        print("JOGO FINALIZADO")
        break
    else:
        print("OPÇÃO INEXISTENTE")
"""
"""
# Condição composta: ano bissexto
Lista 2, ex.4 - Diga se o ano é bissexto (divisível por 4 e não por 100, ou divisível por 400).
-----
ano = int(input("Ano: "))
if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
    print("Ano bissexto")
else:
    print("Ano não bissexto")
"""
"""
# Strings: contar vogais
Avaliativo 6 - Conte as vogais de uma palavra ou frase.
-----
texto = input("Texto: ")
contador = 0
for letra in texto:
    if letra in "aeiouAEIOU":
        contador += 1
print("Quantidade de vogais:", contador)
"""
"""
# Strings: percorrer de trás para frente
Lista 2, ex.8 - Imprima a palavra invertida, sem pular linha entre as letras.
-----
palavra = input("Palavra: ")
for i in range(len(palavra) - 1, -1, -1):
    print(palavra[i], end="")
"""
"""
# match: dia da semana
Avaliativo 5 - Número de 1 a 7 vira o nome do dia (1 = Domingo). Outro valor: 'Dia inválido'.
-----
dia = int(input("Número de 1 a 7: "))
match dia:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda-feira")
    case 3:
        print("Terça-feira")
    case 4:
        print("Quarta-feira")
    case 5:
        print("Quinta-feira")
    case 6:
        print("Sexta-feira")
    case 7:
        print("Sábado")
    case _:
        print("Dia inválido")
"""
"""
# match: calculadora (com divisão por zero)
Avaliativo 7 - Leia dois números e uma operação (+, -, *, /) e mostre o resultado. Corrigido: trata divisão por zero.
-----
n1 = float(input("Primeiro número: "))
n2 = float(input("Segundo número: "))
operacao = input("Operação (+, -, *, /): ")
match operacao:
    case "+":
        print("Resultado:", n1 + n2)
    case "-":
        print("Resultado:", n1 - n2)
    case "*":
        print("Resultado:", n1 * n2)
    case "/":
        if n2 != 0:
            print("Resultado:", n1 / n2)
        else:
            print("Erro: divisão por zero.")
    case _:
        print("Operação inválida")
"""
"""
# Valor + dado associado (aluno destaque)
Avaliativo 9 - Leia nome e nota de 5 alunos. Mostre a média da turma e o nome do aluno com maior nota.
-----
soma_notas = 0
maior_nota = -1
destaque = ""
for i in range(5):
    nome = input("Nome do aluno: ")
    nota = float(input("Nota final: "))
    soma_notas += nota
    if nota > maior_nota:
        maior_nota = nota  # atualize os DOIS juntos
        destaque = nome
print("Média da turma:", soma_notas / 5)
print("Aluno destaque:", destaque)
"""
"""
# Menu com match
Avaliativo 10 - Menu: 1 tamanho do texto, 2 par ou ímpar, 3 sair.
-----
while True:
    print("1. Tamanho do Texto | 2. Par ou Ímpar | 3. Sair")
    opcao = int(input("Escolha uma opção: "))
    match opcao:
        case 1:
            texto = input("Texto: ")
            print("Quantidade de caracteres:", len(texto))
        case 2:
            numero = int(input("Número inteiro: "))
            if numero % 2 == 0:
                print("Par")
            else:
                print("Ímpar")
        case 3:
            print("Programa encerrado")
            break
        case _:
            print("Opção inválida")
"""


# ============================================================
#       B. PENDENTES (sem solução)
# ============================================================

"""
# PENDENTES - enunciados do professor (Lista 1) AINDA SEM SOLUÇÃO.
# Resolva no arquivo de treino e cole a solução aqui depois.
# Removidos por serem repetidos: 27=ex.12 | 28=ex.13 | 31=ex.15 | 34 e 36=Prova 1 Q1
#                                 37=30 | 38=33 | 41=40 | 43=ex.20

30) Ler um número do teclado e imprimir todos os números de 1 até o número lido.
Imprimir o produto dos números.

22) Leitura sucessiva de valores numéricos; apresentar somatório, média e total
de valores lidos. Ler enquanto os valores forem positivos (parar no negativo).

23) Ler valores positivos inteiros até que um negativo seja informado. Ao final,
apresentar o maior e o menor valor informado.

26) Receber vários números e verificar se são quadrados perfeitos. Termina quando
o usuário digitar um número menor ou igual a zero.

33) Ler valores inteiros até ser lido o valor 99. Então escrever a soma e a média
dos valores lidos.

39) Solicitar a idade de várias pessoas e imprimir: total de pessoas com menos de
21 anos e total com mais de 50 anos. Termina quando a idade for 99.

40) Solicitar um número entre 1 e 4. Se for diferente, mostrar "entrada inválida"
e solicitar novamente. Se correto, mostrar o número digitado.

42) Receber valores n no teclado e determinar o maior. O programa termina quando
o usuário digitar zero.
"""


# ============================================================
#       C. PROVA 1
# ============================================================

"""
# Q1 - Sentinela + filtro (múltiplos de 3)
Leia inteiros até digitar 0. No final: soma, média, maior e menor dos múltiplos de 3.
-----
soma = 0
contador = 0
maior = None
menor = None
while True:
    numero = int(input("Número (0 para encerrar): "))
    if numero == 0:
        break
    if numero % 3 == 0:
        soma += numero
        contador += 1
        if maior is None or numero > maior:
            maior = numero
        if menor is None or numero < menor:
            menor = numero
print("Soma dos múltiplos de 3:", soma)
if contador > 0:
    print("Média:", soma / contador)
    print("Maior:", maior, "Menor:", menor)
else:
    print("Nenhum múltiplo de 3 foi digitado.")
"""
"""
# Q2 - match definindo valor + troco
Menu da cafeteria: 1 Expresso (5.00), 2 Capuccino (7.50), 3 Macchiato (8.00). Leia a opção e o valor pago. Mostre o troco; se pago < preço: 'Saldo Insuficiente'; opção fora do menu (case _): 'Opção de bebida inválida'.
-----
print("1 - Expresso (R$ 5.00) | 2 - Capuccino (R$ 7.50) | 3 - Macchiato (R$ 8.00)")
opcao = int(input("Escolha sua bebida: "))
match opcao:
    case 1:
        preco = 5.00
    case 2:
        preco = 7.50
    case 3:
        preco = 8.00
    case _:
        preco = 0
        print("Opção de bebida inválida.")
if opcao in [1, 2, 3]:
    pagamento = float(input("Quanto você vai pagar? R$ "))
    if pagamento < preco:
        print("Saldo Insuficiente")
    else:
        print("Troco: R$", round(pagamento - preco, 2))
"""
"""
# Q3 - Contagem em string (dois contadores)
Leia uma frase e, percorrendo caractere por caractere, conte os espaços em branco e as letras 'A' (somente maiúscula).
-----
frase = input("Frase: ")
espacos = 0
letras_a = 0
for caractere in frase:
    if caractere == " ":
        espacos += 1
    if caractere == "A":
        letras_a += 1
print("Espaços:", espacos)
print("Letras A maiúsculas:", letras_a)
"""
"""
# Q4 - Validação de senha com símbolo
Peça uma senha até ter no mínimo 8 caracteres e um símbolo especial (_, - ou @; a solução aceita também #). Ao aceitar, mostre mensagem de sucesso.
-----
while True:
    senha = input("Cadastre uma senha: ")
    if len(senha) >= 8 and any(c in "_-@#" for c in senha):
        print("Senha cadastrada com sucesso!")
        break
    else:
        print("Senha inválida. Use 8+ caracteres e um símbolo (_, -, @ ou #).")
"""


# ============================================================
#       D. PADRÕES DE PROVA
# ============================================================

"""
# if/elif em faixas (desconto)
Compras >= 500: 20% de desconto; de 200 a 499.99: 10%; abaixo de 200: nenhum. Mostre o valor final.
-----
valor = float(input("Valor da compra: "))
if valor >= 500:
    percentual = 20
elif valor >= 200:
    percentual = 10
else:
    percentual = 0
print("Valor final:", valor * (1 - percentual / 100))
"""
"""
# Caixa eletrônico (match + saldo insuficiente)
Menu: 1 saldo, 2 depósito, 3 saque, 4 sair. Saque maior que o saldo: 'Saldo Insuficiente'.
-----
saldo = 10000.0
while True:
    opcao = int(input("1-Saldo 2-Depósito 3-Saque 4-Sair: "))
    match opcao:
        case 1:
            print("Saldo:", saldo)
        case 2:
            saldo += float(input("Depósito: "))
        case 3:
            saque = float(input("Saque: "))
            if saque > saldo:
                print("Saldo Insuficiente")
            else:
                saldo -= saque
        case 4:
            print("Programa encerrado.")
            break
        case _:
            print("Opção inválida")
"""
"""
# Loop + match + conversão para string
Leia inteiros até 0. Para cada um, peça D (dobro) ou M (metade) e mostre o resultado convertido para texto com str().
-----
while True:
    numero = int(input("Número inteiro (0 para sair): "))
    if numero == 0:
        break
    letra = input("D (dobro) ou M (metade): ")
    match letra:
        case "D":
            print("Dobro: " + str(numero * 2))
        case "M":
            print("Metade: " + str(numero / 2))
        case _:
            print("Opção inválida")
"""
"""
# Validação de faixa (repete até ser válido)
Peça um número entre 1 e 4. Se inválido, mostre 'entrada inválida' e peça de novo.
-----
numero = int(input("Número (1 a 4): "))
while numero < 1 or numero > 4:
    print("Entrada inválida")
    numero = int(input("Número (1 a 4): "))
print("Você digitou:", numero)
"""
"""
# Tentativas limitadas (for + break)
Senha fixa 1234, no máximo 3 tentativas. Acertou: 'Acesso Permitido'. Errou as 3: 'Cofre Bloqueado'.
-----
acesso = False
for i in range(3):
    if input("Senha: ") == "1234":
        print("Acesso Permitido")
        acesso = True
        break
    print("Senha incorreta. Restam", 3 - (i + 1), "tentativas.")
if not acesso:
    print("Cofre Bloqueado")
"""
"""
# Número primo
Diga se um número é primo. Achou um divisor entre 2 e n-1: não é primo.
-----
numero = int(input("Número: "))
primo = numero > 1
for i in range(2, numero):
    if numero % i == 0:
        primo = False
        break
print("Primo" if primo else "Não é primo")
"""


# ============================================================
#       E. AGENDA TELEFÔNICA
# ============================================================

"""
# Agenda telefônica (menu + lista)
1 Consultar, 2 Incluir, 3 Alterar (mesma posição), 4 Excluir (1ª ocorrência), 5 Imprimir, 6 Abandonar.
-----
agenda = []
while True:
    print("\n1-Consultar 2-Incluir 3-Alterar 4-Excluir 5-Imprimir 6-Abandonar")
    opcao = int(input("Opção: "))
    match opcao:
        case 1:
            nome = input("Nome: ")
            if nome in agenda:
                print("Encontrado:", nome)
            else:
                print("Não encontrado.")
        case 2:
            agenda.append(input("Nome: "))
        case 3:
            nome = input("Nome a alterar: ")
            if nome in agenda:
                pos = agenda.index(nome)
                agenda[pos] = input("Novo nome: ")
            else:
                print("Não encontrado.")
        case 4:
            nome = input("Nome a excluir: ")
            if nome in agenda:
                agenda.remove(nome)
            else:
                print("Não encontrado.")
        case 5:
            for nome in agenda:
                print(nome)
        case 6:
            break
        case _:
            print("Opção inválida.")
"""


# ============================================================
#       F. Praticando Recursividade
# ============================================================

"""
Segue uma lista de exerícios para consolidar o conhecimento apresentado.
Essa lista vai valer 1,0 ponto.
A atividade deve ser feita individualmente, manuscrita, digitalizada e postada na plataforma, no formato .PDF
A postagem deverá ser realizada até o dia 09/11.
O não cumprimento de qualquer uma das regras resultará na penalidade da nota.
Lista de Exercícios de Funções:
"""

"""
1. Soma dos Números até N
Enunciado: Crie uma função recursiva chamada soma_ate que receba um número inteiro positivo e retorne a soma de todos os números de 1 até n.
Exemplo de chamada: soma_ate(5)
Exemplo de saída: 15 (pois 5 + 4 + 3 + 2 + 1 = 15)
"""
"""
def soma_ate(numero):
    if numero == 0:
        return 0
    return numero + soma_ate(numero - 1)
numero = int(input("Digite um número: "))
print("Soma de 1 até", numero, "=", soma_ate(numero))
"""

"""
2. Contagem Regressiva
Enunciado: Escreva uma função recursiva chamada contagem_regressivaNão que receba um número e o imprima na tela. Em seguida, a função deve chamar a si mesma para imprimir o número anterior, até chegar a zero. Quando chegar a zero, imprima "Fim!".
Exemplo de chamada: contagem_regressiva(3)
Exemplo de saída: ```text 3 2 1 0 Fim!
"""
"""
def contagem_regressiva(numero):
    if numero == 0:
        print(0)
        print("Fim!")
    else:
        print(numero)
        contagem_regressiva(numero - 1)
contagem_regressiva(3)
"""

"""
3. Multiplicação por Somas Sucessivas
Enunciado: Escreva uma função recursiva chamada multiplicar(a, b) que retorne o resultado da multiplicação de a por b usando apenas o operador de soma (+). Lembre-se que multiplicar é somar o mesmo número repetidas vezes.
Exemplo de chamada: multiplicar(4, 3)
Exemplo de saída: 12 (pois 4 + 4 + 4 = 12)
"""
"""
def multiplicar(a, b):
    if b == 0:
        return 0
    return a + multiplicar(a, b - 1)
print(multiplicar(4, 3))
"""

"""
4. Potência de um Número
Enunciado: Crie uma função recursiva chamada potencia(base, expoente) que calcule o resultado de uma base elevada a um expoente. Lembre-se do caso base: qualquer número elevado a zero é 1.
Exemplo de chamada: potencia(2, 4)
Exemplo de saída: 16
"""
"""
def potencia(base, expoente):
    if expoente == 0:
        return 1
    return base * potencia(base, expoente - 1)
exp = potencia(2, 4)
print(exp)
"""

"""
5. Soma dos Elementos de uma Lista
Enunciado: Escreva uma função recursiva chamada soma_lista(lista) que receba uma lista de números e retorne a soma de todos os seus elementos. Lembre-se que você pode separar a lista no primeiro elemento (lista[0]) e no restante da lista (lista[1:]).
Exemplo de chamada: soma_lista([2, 4, 6, 8])
Exemplo de saída: 20
"""
"""
def soma_lista(lista):
    if lista == []:
        return 0
    return lista[0] + soma_lista(lista[1:])
print(soma_lista([2, 4, 6, 8]))
"""

"""
6. Contar Elementos de uma Lista
Enunciado: Crie uma função recursiva chamada tamanho_lista(lista) que calcule quantos elementos existem dentro de uma lista, sem utilizar a função nativa len(). O caso base é quando a lista fica vazia (tamanho 0).
Exemplo de chamada: tamanho_lista(['a', 'b', 'c', 'd'])
Exemplo de saída: 4
"""
"""
def tamanho_lista(lista):
    if lista == []:
        return 0
    return 1 + tamanho_lista(lista[1:])
print(tamanho_lista(["a", "b", "c", "d"]))
"""

"""
7. Contar Ocorrências de uma Letra
Enunciado: Escreva uma função recursiva chamada contar_letra(texto, letra) que receba uma string e uma letra específica. A função deve retornar quantas vezes aquela letra aparece no texto.
Exemplo de chamada: contar_letra("banana", "a")
Exemplo de saída: 3
"""
"""
def contar_letra(texto, letra):
    if texto == "":
        return 0
    if texto[0] == letra:
        return 1 + contar_letra(texto[1:], letra)
    return contar_letra(texto[1:], letra)
print(contar_letra("banana", "a"))
"""

"""
8. Procurar um Número na Lista
Enunciado: Crie uma função recursiva chamada existe_na_lista(lista, alvo) que retorne True se o número alvo estiver dentro da lista, ou False se não estiver. A função deve verificar o primeiro elemento e passar o restante da lista para a próxima chamada.
Exemplo de chamada: existe_na_lista([10, 20, 30], 20)
Exemplo de saída: True
"""
"""
def existe_na_lista(lista, alvo):
    if lista == []:
        return False
    if lista[0] == alvo:
        return True
    return existe_na_lista(lista[1:], alvo)
print(existe_na_lista([10, 20, 30], 20))
"""

"""
9. Verificar se é Palíndromo
Enunciado: Um palíndromo é uma palavra que se lê da mesma forma de trás para frente (ex: "arara"). Escreva uma função recursiva eh_palindromo(palavra) que verifique se a primeira letra é igual à última. Se for, ela deve continuar verificando o miolo da palavra. Retorne True ou False.
Exemplo de chamada: eh_palindromo("radar")
Exemplo de saída: True
"""
"""
def eh_palindromo(palavra):
    if len(palavra) <= 1:
        return True
    if palavra[0] != palavra[-1]:
        return False
    return eh_palindromo(palavra[1:-1])
print(eh_palindromo("radar"))
"""

"""
10. Imprimir Lista de Trás para Frente
Enunciado: Crie uma função recursiva chamada imprimir_invertido(lista) que receba uma lista e imprima seus elementos de trás para frente, um por linha. O segredo é fazer a chamada recursiva antes do comando de impressão (print).
Exemplo de chamada: imprimir_invertido([1, 2, 3])
Exemplo de saída: 3, 2, 1
"""
"""
def imprimir_invertido(lista):
    if lista == []:
        return
    imprimir_invertido(lista[1:])
    print(lista[0])
imprimir_invertido([1, 2, 3])
"""


# ============================================================
#       G. Lista de Exercícios de Revisão
# ============================================================
"""
1.   Produto   Escalar   Básico   (Apenas   Função)  Escreva   uma   função   chamada  calcular_produto que receba uma lista de números inteiros e retorne a multiplicação  de todos os seus elementos. Se a lista estiver vazia, a função deve retornar 0.
"""
"""
def calcular_produto(li):
    if not li:
        return 0
    resultado = 1
    for numero in li:
        resultado *= numero
    return resultado
li = [5, 4, 5, 8, 6]
print(calcular_produto(li))
"""

"""
2.   Intercalação   Simples   (Função   +   Programa   Principal)  Crie   uma   função  intercalar_listas que receba duas listas de números inteiros e retorne uma terceira  lista contendo os elementos de ambas intercalados um a um. •Programa Principal:  Escreva o código que solicita ao usuário que digite 4  números para a primeira lista e 4 números para a segunda lista. Em seguida, o  programa deve chamar a função e imprimir a lista intercalada resultante.
"""
"""
def interlacar_listas(li1, li2):
    li3 = []
    for i in range(len(li1)):
        li3.append(li1[i])
        li3.append(li2[i])
    return li3
li1 = []
li2 = []
for i in range(4):
    li1.append(int(input("Digite um numero para primeira lista: ")))
    li2.append(int(input("Digite um numero para segunda lista: ")))
print(interlacar_listas(li1, li2))
"""

"""
3.   Filtro   de   Positivos   Estritos   (Apenas   Função)  Desenvolva   uma   função  filtrar_positivos que receba uma lista com números variados (positivos, negativos e  zeros). A função deve varrer essa lista e retornar uma nova lista contendo apenas os  valores maiores que zero, mantendo a ordem original.
"""
"""
def filtrar_positivos(li):
    liN = []
    for numero in li:
        if numero > 0:
            liN.append(numero)
    return liN
li = [1, -3, 0, 5, -7, 0]
print(filtrar_positivos(li))
"""

"""
4. Média Ponderada Manual (Função + Programa Principal) Escreva uma função  media_ponderada que receba duas listas como parâmetros (notas e pesos) e retorne  a média ponderada matemática. •Programa Principal:  Crie um laço de repetição que pergunte ao usuário  quantas avaliações ele deseja cadastrar. A partir disso, leia a nota e o peso de  cada avaliação, armazene nas respectivas listas, chame a função e exiba a média final formatada.
"""
"""
def media_ponderada(notas, pesos):
    soma_notas = 0
    soma_pesos = 0

    for i in range(len(notas)):
        soma_notas += notas[i] * pesos[i]
        soma_pesos += pesos[i]
    return soma_notas / soma_pesos
notas = []
pesos = []
avaliacoes = int(input("Quantas avaliações você deseja cadastrar? "))
for i in range(avaliacoes):
    notas.append(int(input("Digite uma nota: ")))
    pesos.append(int(input("Digite um peso para essa nota: ")))
print(f"Média ponderada: {media_ponderada(notas, pesos):.2f}")
"""

"""
5.   Verificador   de   Crescimento   (Apenas   Função)  Crie   uma   função  esta_ordenada_crescente que analise uma lista de inteiros e retorne True se todos os elementos estiverem estritamente em ordem crescente, e  False  caso contrário. A  verificação deve parar (usando break ou return) no momento em que a condição for quebrada.
"""
"""
def esta_ordenada_crescente(li):
    for i in range(len(li) - 1):
        if li[i] >= li[i + 1]:
            return False
    return True
li = [1, 2, 3, 4]
print(esta_ordenada_crescente(li))
"""

"""
6. Identificador do Último Índice (Função + Programa Principal) Desenvolva uma função chamada buscar_ultima_ocorrencia que receba uma lista e um número alvo, retornando o índice da última vez que o alvo apareceu (ou -1 se não existir). •Programa   Principal:  Crie   um   laço  while  que permita ao usuário inserir números em uma lista até que ele digite uma palavra como "fim". Depois, peça o número alvo, chame a função e exiba uma mensagem informando a posição encontrada ou se o alvo não existe.
"""
"""
def buscar_ultima_ocorrencia(li, alvo):
    ultima_posicao = -1
    for i in range(len(li)):
        if li[i] == alvo:
            ultima_posicao = i
    return ultima_posicao
li = []
while True:
    numero = input("Digite um numero para adicionar à lista ou Fim para parar: ")
    if numero.lower() == "fim":
        break
    li.append(int(numero))
alvo = int(input("Digite um numero alvo: "))
resultado = buscar_ultima_ocorrencia(li, alvo)
if resultado != -1:
    print("Última ocorrência encontrada na posição {resultado}.")
else:
    print("Alvo não existe na lista.")
"""

"""
7. Diferença Simétrica - XOR de Listas (Apenas Função)  Escreva uma função diferenca_simetrica que receba duas listas sem elementos repetidos internamente. A função deve retornar uma nova lista contendo apenas os elementos que estão 
presentes em uma das listas, mas não em ambas.
"""
"""
def diferenca_simetrica(li1, li2):
    li3 = []
    for numero in li1:
        if numero not in li2:
            li3.append(numero)
    for numero in li2:
        if numero not in li1:
            li3.append(numero)
    return li3
li1 = [3, 6, 7, 8]
li2 = [3, 6, 7, 9]
print(diferenca_simetrica(li1, li2))
"""

"""
8.   Rotação   Circular   -   Shift   (Função   +   Programa   Principal)  Crie   uma   função rotacionar_lista que receba uma lista e um número inteiro $k$, deslocando todos os elementos $k$ posições para a direita (os últimos voltam para o início). •Programa Principal:  Peça ao usuário para fornecer uma lista de números separados por espaço (ele pode digitar tudo na mesma linha ou usar um laço para preencher). Peça também o valor de deslocamento $k$. Chame a função e exiba a lista rotacionada na tela.
"""
"""
def rotacionar_lista(lista, k):
    k = k % len(lista)
    return lista[-k:] + lista[:-k]

numeros = input("Digite os números separados por espaço: ")
lista = list(map(int, numeros.split()))
k = int(input("Digite o deslocamento: "))
resultado = rotacionar_lista(lista, k)
print("Lista rotacionada:", resultado)
"""

"""
9. Frequência de Elementos em Paralelo (Apenas Função) Desenvolva uma função contar_frequencias  que receba uma lista qualquer. A função deve retornar duas novas listas: a primeira contendo apenas os itens únicos (sem repetição) e a segunda contendo a quantidade de vezes que cada item apareceu, posicionada exatamente no mesmo índice correspondente da primeira lista.
"""
"""
def contar_frequencias(li):
    li2 = []
    li3 = []
    for numero in li:
        if numero not in li2:
            li2.append(numero)
    for numero in li2:
        li3.append(li.count(numero))
    return li2, li3
li = [3, 6, 7, 8, 6, 8, 9]
itens_unicos, frequencias = contar_frequencias(li)
print("Itens únicos:", itens_unicos)
print("Frequências:", frequencias)
"""

"""
10.   Soma   Cumulativa   -   Prefixo   (Apenas   Função)  Escreva   uma   função soma_cumulativa  que receba uma lista de números. A função deve retornar uma nova lista do mesmo tamanho, onde o valor em cada posição $i$ seja equivalente à soma de todos os elementos da lista original do índice 0 até o índice $i$.
"""
"""
def soma_cumulativa(li):
    nova_lista = []
    soma = 0
    for i in li:
        soma = soma + i
        nova_lista.append(soma)
    return nova_lista
li = [2, 4, 3, 5, 1]
print(soma_cumulativa(li))
"""

"""
11. Sublistas de Soma Específica (Função + Programa Principal) Crie uma função encontrar_sublistas que receba uma lista de inteiros positivos e um número alvo. A função deve iterar sobre a lista para imprimir todas as sequências contínuas de números cuja soma seja exatamente igual ao alvo. •Programa Principal: Simule um sistema de caixa registradora. O usuário deve digitar o valor de várias transações ao longo do dia, encerrando com 0. Depois, ele  digita  um valor   de  auditoria  (o  alvo). O  programa  deve  exibir   quais sequências de transações bateram com aquele valor.
"""
"""
def encontrar_sublistas(li, alvo):
    for i in range(len(li)):
        soma = 0
        sublista = []
        for j in range(i, len(li)):
            soma += li[j]
            sublista.append(li[j])
            if soma == alvo:
                print(sublista)
li = []
while True:
    dig = int(input("Digite o valor da transação (0 para encerrar): "))
    if dig == 0:
        break
    else:
        li.append(dig)
alvo = int(input("Digite o valor da auditoria: "))
encontrar_sublistas(li, alvo)
"""

"""
12. Busca Binária Iterativa (Apenas Função) Desenvolva uma função busca_binaria que receba uma lista previamente ordenada e um valor alvo. Utilizando um laço while, implemente a lógica clássica de divisão pela metade para encontrar o alvo. Retorne o índice onde o valor foi encontrado ou -1 se ele não estiver na lista.
"""
"""
def busca_binaria(li, alvo):
    inicio = 0
    fim = len(li) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if li[meio] == alvo:
            return meio
        elif li[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
alvo = int(input("Digite o número que deseja encontrar: "))
resultado = busca_binaria(li, alvo)
print("Índice encontrado:", resultado)
"""

"""
13. Soma de Elementos Recursiva (Função + Programa Principal)  Escreva uma função recursiva soma_recursiva que receba uma lista de números e retorne a soma utilizando apenas chamadas a si mesma (sem for ou while).
•Programa   Principal:  Desenvolva   um   fluxo   que   cadastre   o   salário   de   5 funcionários em uma lista, invoque a função recursiva e imprima a folha de pagamento total da empresa.
"""
"""
def soma_recursiva(li):
    if len(li) == 0:
        return 0
    return li[0] + soma_recursiva(li[1:])
li = []
contador = 0
while contador < 5:
    salario = float(input(f"Digite o salário do funcionário {contador + 1}: "))
    li.append(salario)
    contador += 1
total = soma_recursiva(li)
print("Salários cadastrados:", li, ". Total da folha de pagamento: R$ {total:.2f}")
"""

"""
14.   Inversão   de   Lista   Recursiva   (Apenas   Função)  Crie   uma   função   recursiva inverter_recursivo  que receba uma lista e retorne uma nova lista com todos os elementos na ordem inversa. A lógica deve focar em desmembrar a lista atual e realocar as extremidades através do empilhamento recursivo.
"""
"""
def inverter_recursivo(li):
    if len(li) == 0:
        return []
    return inverter_recursivo(li[1:]) + [li[0]]
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Lista original:", li, "Lista invertida:", inverter_recursivo(li))
"""

"""
15. Conversão Decimal para Binário Recursiva (Função + Programa Principal) Desenvolva uma função recursiva  decimal_para_binario  que receba um número inteiro   positivo   na   base   decimal   e   retorne   uma  string  correspondente   à   sua representação na base binária, aplicando as divisões sucessivas por 2.•Programa Principal:  Crie um menu em  loop infinito  (while True) onde o usuário digitaum número para conversão. Se ele digitar um número negativo, o programa deve exibir uma mensagem de encerramento e quebrar o laço (break).
"""
"""
def decimal_para_binario(numero):
    if numero < 2:
        return str(numero)
    return decimal_para_binario(numero // 2) + str(numero % 2)
while True:
    numero = int(input("Digite um número para converter (negativo para sair): "))
    if numero < 0:
        print("Encerrando o programa...")
        break
    resultado = decimal_para_binario(numero)
    print("Representação binária:", resultado)
"""

"""
16. Multiplicação Russa Recursiva (Apenas Função)  A técnica de "Multiplicação Russa" encontra o produto de dois números $A$ e $B$ dividindo $A$ pela metade (divisão inteira) e multiplicando $B$ por 2 repetidas vezes. Os valores de $B$ só entram na soma final quando o  $A$ correspondente for  ímpar. Crie a função recursiva multiplicacao_russa que aplique esse princípio.
"""
"""
def multiplicacao_russa(a, b):
    if a == 0:
        return 0
    if a % 2 != 0:
        return b + multiplicacao_russa(a // 2, b * 2)
    return multiplicacao_russa(a // 2, b * 2)
print(multiplicacao_russa(18, 25))
"""

"""
17. O Caminho do Robô - Grid 2D (Função + Programa Principal) Imagine um robô no canto superior esquerdo de um grid $M \times N$ (ex: posição 0,0) que precisa chegar ao canto inferior direito (M-1, N-1). Ele só pode andar para a direita ou para baixo. Crie uma função recursiva contar_caminhos que receba $M$ e $N$ e retorne a quantidade de caminhos possíveis.•Programa   Principal:  Solicite   ao   usuário   que   informe   as   dimensões   do tabuleiro (quantidade de linhas e colunas), chame a função e exiba algo como: "Para um grid 3x3, o robô tem X caminhos possíveis".
"""
"""
def contar_caminhos(m, n):
    if m == 1 or n == 1:
        return 1
    return contar_caminhos(m - 1, n) + contar_caminhos(m, n - 1)
linhas = int(input("Digite a quantidade de linhas: "))
colunas = int(input("Digite a quantidade de colunas: "))
resultado = contar_caminhos(linhas, colunas)
print("Para um grid {linhas}x{colunas}, o robô tem {resultado} caminhos possíveis.")
"""

"""
18. Fusão de Listas Ordenadas (Apenas Função) Escreva uma função mesclar_listas que receba duas listas de inteiros já ordenadas crescentemente. A função deve utilizar lógica estruturada em laços de repetição (comparando os cabeçalhos das listas a cada iteração) para retornar uma terceira lista contendo todos os elementos, garantindo que o resultado final também esteja perfeitamente ordenado.
"""
"""
def mesclar_listas(lista1, lista2):
    resultado = []
    i = 0
    j = 0
    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            resultado.append(lista1[i])
            i += 1
        else:
            resultado.append(lista2[j])
            j += 1
    while i < len(lista1):
        resultado.append(lista1[i])
        i += 1

    while j < len(lista2):
        resultado.append(lista2[j])
        j += 1
    return resultado
lista1 = [1, 3, 5, 7]
lista2 = [2, 4, 6, 8]
print("Lista mesclada:", mesclar_listas(lista1, lista2))
"""

"""
19. Achatar Listas Aninhadas (Apenas Função) Desenvolva uma função recursiva achatar_lista  que receba uma lista contendo diversos níveis de profundidade e retorne uma única lista unidimensional com todos os valores. Exemplo: [1, [2, [3, 4]], 5] se transforma em [1, 2, 3, 4, 5].Dica: Utilize o comando if type(elemento) is list: para que sua lógica consiga distinguir se o item iterado é um número comum ou uma nova sublista.
"""
"""
def achatar_lista(li):
    resultado = []
    for elemento in li:
        if type(elemento) is list:
            resultado.extend(achatar_lista(elemento))
        else:
            resultado.append(elemento)
    return resultado
li = [1, [2, [3, 4]], 5]
print("Lista original:", li)
print("Lista achatada:", achatar_lista(li))
"""

"""
20. Gerador de Permutações (Função + Programa Principal)  Crie uma função recursiva gerar_permutacoes que receba uma lista com $N$ elementos únicos (ex: [1, 2, 3]). A função não deve retornar nada, mas sim utilizar a recursividade para imprimir diretamente na tela todas as combinações possíveis.•Programa Principal: Peça ao usuário para digitar uma palavra de 3 ou 4 letras distintas. Converta essa palavra em uma lista de caracteres (ex: ['a', 'b', 'c']), passe para a função e veja o programa gerar todos os anagramas possíveis na tela.
"""
"""
def gerar_permutacoes(li, prefixo=""):
    if len(li) == 0:
        print(prefixo)
        return
    for i in range(len(li)):
        letra = li[i]
        restante = li[:i] + li[i + 1 :]
        gerar_permutacoes(restante, prefixo + letra)
while True:
    palavra = input("Digite uma palavra com 3 ou 4 letras distintas: ")
    if len(palavra) in (3, 4) and len(set(palavra)) == len(palavra):
        break
    print("Palavra inválida. Tente novamente.")
letras = list(palavra)
print("\nPermutações possíveis:")
gerar_permutacoes(letras)
"""


# ============================================================
#       F. Praticando Funções(exercicios que o professor fez na aula)
# ============================================================


# Faça um programa onde uma função receba uma
# lista de valores e retorne o somatório de todos
# os valores pares dessa lista
"""
def soma_lpar(valores):
    soma = 0
    for i in valores:
        if i % 2 == 0:
            soma = soma + i
    return soma

# Chamada da função
lista01 = [1, 2, 3, 4, 5, 6]
resultado = soma_lpar(lista01)
print("Somatorio dos pares: ", resultado)
"""

# Faça uma função que receba do usuário um valor
# inteiro positivo qualquer e, em seguida, informe
# se esse valor é primo ou não
# OBS: Um número é primo se for divisível APENAS por 1
# e por ele mesmo.
"""
def primo():
    valor = int(input("Digite um valor inteiro positivo qualquer: "))
    for i in range(2, valor):
        if valor % i == 0:
            print("Não é primo...")
            return
    print("É primo...")
    return

# Chamada da função
primo()
"""


# Faça uma função recursiva que receba um valor inteiro positivo
# qualquer, n, e retorne o somatório de todos os valores divisiveis
# por 3, menores ou iguais a esse n.
"""
def soma_rec3(n):
    if n == 3:
        return 3
    if n % 3 == 0:
        return n + soma_rec3(n - 1)
    return soma_rec3(n - 1)

# Chamada da função
print(soma_rec3(6))
"""
