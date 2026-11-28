# ============================================================
#       TREINO PARA PROVA 2 - ALGORITMOS PYTHON (PROVA SÁBADO, DIA 28, DE MANHÃ)
# ============================================================
# SITUAÇÃO (dia 25): A, B, C e a revisão do professor (L) já foram feitas. O ponto fraco é
# RECURSÃO: o que a IA escreveu (L11 a L20) NÃO conta como estudado. Só conta o que você
# escreve do zero, à mão. Plano de 2 dias (26 e 27), 1h30 por dia.
#
# ÍNDICE
#   PLANO POR DIA (logo abaixo)        S. Simulados (dia 27)
#   R. Recursão: R1 a R12              T. Recursão extra (8 exercícios novos)
#   L. Revisão do professor (feita)    A, P1, B, C, D, O: material já feito / reserva
#
# ------------------------------------------------------------
# DIA 26 (qui) - RECURSÃO (a base de tudo) ......................... ~85 min
#   1) 10 min: TESTE DE MESA no papel de soma_recursiva([2, 4, 6]) (L13): desenhe as chamadas
#      empilhando (soma_recursiva([2,4,6]) -> [4,6] -> [6] -> [] ) e depois resolvendo de baixo para cima.
#   2) Cubra o código da IA e escreva DO ZERO, no papel, nesta ordem (~8 a 10 min cada):
#        L13 (soma_recursiva) -> L14 (inverter_recursivo) -> R3 (potencia) -> R5 (contar_letra)
#        -> R6 (existe_na_lista) -> R1 (contagem_regressiva) -> T1 (contar_pares)
#   3) Travou além de 10 min? Escreva "# REFAZER", olhe só o MOLDE e tente de novo. Não empaque.
#   4) 10 min finais: digite no computador e teste o que escreveu no papel.
#
# DIA 27 (sex, véspera) - SIMULADO + CORREÇÃO ....................... ~90 min
#   1) SIMULADO 1 no papel, SEM consultar, cronometrado: S1-Q1, S1-Q2, S1-Q4 (55 a 60 min)
#   2) Corrija rodando no computador (15 min) e anote cada erro
#   3) Refaça só o que errou, e o que ficou "# REFAZER" ontem (10 min)
#   4) Se sobrar tempo: leia as seções 5, 6 e 7 do Python_Resumo.py (10 min)
#   Durma cedo. Nada de conteúdo novo.
#
# DIA 28 (sáb) - PROVA. Leia a prova inteira antes. Comece pelo que você domina.
#
# SOBROU TEMPO? Nesta ordem: R7, R8, L15 (do zero), S1-Q3, T2 a T8, L16, L12 (entender), R2, R9 a R12.
# NÃO ESTUDE: L11, L17, L19, L20 (fora do nível da prova; no máximo leia e entenda).
#
# MOLDE DE RECURSÃO (escreva no topo da folha na prova)
#   1) CASO BASE: o caso mais simples (n == 0, lista == [], texto == "") -> return direto
#   2) MINHA PARTE: o que ESTA chamada faz com n, lista[0] ou texto[0]?
#   3) DELEGO O RESTO: chame a própria função com algo MENOR (n - 1 | lista[1:] | texto[1:])
#      e combine com + (ou com um if/else).
#   Caso base com o tipo certo: 0 para número, [] para lista, "" para texto.
#   Resultado de lista: use [lista[0]] com colchetes ao somar listas.
#
# ERROS PARA VIGIAR NA PROVA: print no lugar de return | esquecer o caso base | chamada recursiva
# sem diminuir o argumento | esquecer int()/float() no input | f-string sem o "f" antes das aspas |
# nome da função diferente do enunciado | index()/remove() sem testar "in" | divisão por zero.
# ============================================================


# ============================================================
#       A. ESTILO PROVA 1 (while/for, if, match, strings) - FEITOS
# ============================================================
# A21 (primo) foi substituído pelo Prof. 5 e Prof. 18 (parte C).

"""
A1) Leia números inteiros até o usuário digitar 0.
No final mostre: soma, média, maior e menor dos números PARES digitados.
Se nenhum par foi digitado, mostre "Nenhum par digitado".
(Cuidado com divisão por zero e com maior/menor começando em None.)
"""

"""
soma = 0
contador = 0
maior = None
menor = None
while True:
    numero = int(input("Digite um numero: "))
    if numero == 0:
        break
    if numero % 2 == 0:
        contador = contador + 1
        soma = soma + numero
        if maior is None or numero > maior:
            maior = numero
        if menor is None or numero < menor:
            menor = numero
if contador > 0:
    print("Soma:", soma, "Média:", (soma / contador), "Menor:", menor, "Maior:", maior)
else:
    print("Nenhum par digitado")
"""

"""
A2) Leia idades de várias pessoas até digitarem 99 (o 99 não conta).
Mostre quantas pessoas têm menos de 21 anos e quantas têm mais de 50 anos.
"""
"""
contador21 = 0
contador50 = 0
while True:
    idade = int(input("Digite sua idade:"))
    if idade == 99:
        break
    if idade < 21:
        contador21 = contador21 + 1
    if idade > 50:
        contador50 = contador50 + 1
print(contador21, "pessoas têm menos de 21 anos e", contador50, "têm mais de 50 anos.")
"""

"""
A3) Leia números até o usuário digitar um valor negativo.
Mostre o somatório, a média e a quantidade de números positivos lidos (sem contar o negativo).
"""
"""
contador = 0
soma = 0
while True:
    numero = float(input("Digite um numero: "))
    if numero < 0:
        break
    if numero > 0:
        contador = contador + 1
    soma = soma + numero
if contador > 0:
    print("Somatório:", soma, "Quantidade:", contador, "Média:", soma / contador)
else:
    print("Nenhum número positivo foi digitado")
"""

"""
A4) Leia exatamente 8 números inteiros (use for).
Mostre quantos são múltiplos de 5 e a soma somente desses múltiplos.
"""
"""
contador = 0
soma = 0
for i in range(8):
    numero = int(input("Digite um numero: "))
    if numero % 5 == 0:
        contador = contador + 1
        soma = soma + numero
print(contador, "são multiplos de 5", "Soma dos multiplos de 5:", soma)
"""

"""
A5) Cardápio da lanchonete:
1 - Hot Dog (R$ 6.00) | 2 - X-Burger (R$ 12.50) | 3 - Pizza fatia (R$ 9.00)
Leia a opção, a quantidade e o valor pago. Use match para definir o preço.
Total = preço * quantidade. Se pago < total: "Saldo Insuficiente".
Senão mostre o troco. Opção fora do menu (case _): "Opção inválida".
"""
"""
print("1 - Hot Dog (R$ 6.00) | 2 - X-Burger (R$ 12.50) | 3 - Pizza fatia (R$ 9.00)")
numero = int(input("Digite sua escolha: "))
quantidade = int(input("Digite a quantidade: "))
pago = float(input("Digite o valor pago: "))
valor = 0
troco = 0
match numero:
    case 1:
        valor = quantidade * 6.00
        troco = pago - valor
        if troco < 0:
            print("Saldo Insuficiente")
        else:
            print(quantidade, "Hot Dog, Valor total:", valor, "Troco:", troco)
    case 2:
        valor = quantidade * 12.50
        troco = pago - valor
        if troco < 0:
            print("Saldo Insuficiente")
        else:
            print(quantidade, "X-Burger, Valor total:", valor, "Troco:", troco)
    case 3:
        valor = quantidade * 9.00
        troco = pago - valor
        if troco < 0:
            print("Saldo Insuficiente")
        else:
            print(quantidade, "Pizza fatia, Valor total:", valor, "Troco:", troco)
    case _:
        print("Opção inválida")
"""

"""
A6) Conversor de moeda com match:
1 - Dólar (R$ 5.00) | 2 - Euro (R$ 5.50) | 3 - Libra (R$ 6.50)
Leia o valor em reais e a opção, e mostre quanto vale na moeda escolhida (valor / cotação).
Opção inexistente: "Moeda inválida".
"""
"""
print("1 - Dólar (R$ 5.00) | 2 - Euro (R$ 5.50) | 3 - Libra (R$ 6.50)")
moeda = int(input("Digite a moeda desejada: "))
valor = float(input("Digite o valor em reais: "))
match moeda:
    case 1:
        convertido = valor / 5.00
        print("Valor em dólares:", convertido)
    case 2:
        convertido = valor / 5.50
        print("Valor em euros:", convertido)
    case 3:
        convertido = valor / 6.50
        print("Valor em libras:", convertido)
    case _:
        print("Moeda inválida")
"""

"""
A7) Leia uma letra de conceito (A, B, C ou D) e use match para mostrar:
A = "Excelente" | B = "Bom" | C = "Regular" | D = "Reprovado".
Qualquer outra letra: "Conceito inválido".
"""
"""
letra = input("Digite A, B, C ou D")
match letra:
    case "A":
        print("Excelente")
    case "B":
        print("Bom")
    case "C":
        print("Regular")
    case "D":
        print("Reprovado")
    case _:
        print("Conceito inválido")
"""

"""
A8) Leia dois números e a operação (+, -, *, /, // ou %) e mostre o resultado com match.
Trate divisão por zero (para /, // e %) e operação inválida.
"""
"""
numero1 = float(input("Digite o primeiro numero: "))
numero2 = float(input("Digite o segundo numero: "))
operacao = input("Digite a operação (+, -, *, /, // ou %): ")
match operacao:
    case "+":
        resultado = numero1 + numero2
        print("Resultado:", resultado)
    case "-":
        resultado = numero1 - numero2
        print("Resultado:", resultado)
    case "*":
        resultado = numero1 * numero2
        print("Resultado:", resultado)
    case "/":
        if numero2 == 0:
            print("Não é possível dividir por zero")
        else:
            resultado = numero1 / numero2
            print("Resultado:", resultado)
    case "//":
        if numero2 == 0:
            print("Não é possível dividir por zero")
        else:
            resultado = numero1 // numero2
            print("Resultado:", resultado)
    case "%":
        if numero2 == 0:
            print("Não é possível dividir por zero")
        else:
            resultado = numero1 % numero2
            print("Resultado:", resultado)
    case _:
        print("Operação inválida")
"""

"""
A9) Imposto sobre salário:
até 2000.00 -> isento | de 2000.01 a 4000.00 -> 10% | acima de 4000.00 -> 20%
Leia o salário e mostre o valor do imposto e o salário líquido.
"""
"""
salario = float(input("Digite o seu salario: "))
if salario <= 2000:
    imposto = 0
elif salario <= 4000:
    imposto = salario * 0.10
else:
    imposto = salario * 0.20
liquido = salario - imposto
print("Imposto:", imposto)
print("Salario liquido:", liquido)
"""

"""
A10) Leia peso e altura e calcule o IMC (peso / altura ** 2). Mostre a classificação:
abaixo de 18.5 "Abaixo do peso" | até 24.99 "Normal" | até 29.99 "Sobrepeso" | 30 ou mais "Obesidade".
"""
"""
peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))
imc = peso / altura**2
if imc < 18.5:
    print("Abaixo do peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidade")
"""

"""
A11) Ingresso do cinema: leia a idade e se é estudante ("s" ou "n").
Menores de 12 e maiores de 60 pagam R$ 10. Estudantes (fora dessas idades) pagam R$ 15.
Os demais pagam R$ 30. Mostre o valor. (Pratique and / or com parênteses.)
"""
"""
idade = int(input("Digite sua idade: "))
estudante = input("Você é estudante (s ou n): ")
if idade < 12 or idade > 60:
    print("Paga 10 reais.")
elif estudante == "s":
    print("Paga 15 reais.")
else:
    print("Paga 30 reais.")
"""

"""
A12) Leia 3 notas (0 a 10) e calcule a média.
média >= 7 "Aprovado" | média >= 5 "Recuperação" | abaixo disso "Reprovado".
Se alguma nota estiver fora de 0 a 10, mostre "Nota inválida" e não calcule a média.
"""
"""
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
    print("Nota inválida")
else:
    media = (nota1 + nota2 + nota3) / 3
    if media >= 7:
        print("Aprovado")
    elif media >= 5:
        print("Recuperação")
    else:
        print("Reprovado")
"""

"""
A13) Leia uma frase. Percorrendo caractere por caractere, conte:
quantos espaços em branco e quantas letras 'e' (minúsculas) existem.
Depois mostre também a quantidade de palavras (espaços + 1).
"""
"""
# Esse fiz sozinho mas precisei consultar nas anotações de for in range
contador = 0
contadorLet = 0
frase = input("Digite uma frase: ")
for i in range(len(frase)):
    if frase[i] == "e":
        contadorLet += 1
    if frase[i] == " ":
        contador += 1
quantidadePalavras = contador + 1
print("Essa frase tem", contadorLet, "letras e, e", contador, "espaços em branco.")
print("Quantidade de palavras:", quantidadePalavras)
"""

"""
A15) Leia uma palavra e diga se ela é um palíndromo (lida de trás para frente é igual).
Exemplos: "arara", "radar" -> sim | "banana" -> não.
Monte a palavra invertida percorrendo de trás para frente.
"""
"""
# Esse nao consegui sozinho, minha tentativa:
palavra = input("Digite uma palavra: ")
palavra_invertida = palavra[::-1]
if i in range(len(palavra)):
    if palavra == palavra_invertida:
        print("Políndromo:", palavra_invertida)
    else:
        print("Não é palidromo")
"""
"""
palavra = input("Digite uma palavra: ")
palavra_invertida = ""
for i in range(len(palavra) - 1, -1, -1):
    palavra_invertida += palavra[i]
if palavra == palavra_invertida:
    print("É um palíndromo:", palavra_invertida)
else:
    print("Não é um palíndromo.")
"""

"""
A17) Cadastro de senha: peça a senha até ela ter no mínimo 6 caracteres e pelo menos um dígito numérico. Ao aceitar, mostre "Senha cadastrada!". Enquanto inválida, mostre o que está faltando.
"""
"""
# Fiz sozinho porem depois percebi que tem jeitos mais simples de fazer e entendi o jeito mais simples
caracteres = False
numero = False
while True:
    senha = input("Digite uma senha de 6 caracteres: ")
    if len(senha) >= 6:
        caracteres = True
    else:
        print("Precisa ter 6 digitos")
    for caractere in senha:
        if caractere.isdigit():
            numero = True
        else:
            numero = False
    if numero == False:
        print("Falta numero")
    if numero == True and caracteres == True:
        print("Senha cadastrada!")
        break

# Simples que o chatgpt fez e eu entendi e achei mais facil mesmo:
while True:
    senha = input("Digite uma senha: ")

    if len(senha) < 6:
        print("Precisa ter pelo menos 6 caracteres.")

    elif not any(c.isdigit() for c in senha):
        print("Precisa ter pelo menos um número.")

    else:
        print("Senha cadastrada!")
        break
"""

"""
A19) Caixa com PIN fixo 4321 e no máximo 3 tentativas.
Acertou: "Acesso Permitido" (e encerra). Errou as 3: "Cartão Bloqueado".
Mostre quantas tentativas restam a cada erro.
"""
"""
# Fiz sozinho porem depois percebi que tem jeitos mais simples de fazer e entendi o jeito mais simples tambem
pin = 4321
tentativa = 0
while True:
    digitado = int(input("Digite o PIN: "))
    if digitado == pin:
        print("Acesso Permitido")
        break
    else:
        tentativa = tentativa + 1
        if tentativa == 1:
            print("Restam 2 tentativas")
        if tentativa == 2:
            print("Restam 1 tentativas")
        if tentativa >= 3:
            print("Restam 0 tentativas")
            print("Cartão Bloqueado")
            break
"""

"""
A23) Caixa eletrônico: saldo inicial R$ 500.00.
Menu: 1 saldo | 2 depósito | 3 saque | 4 sair (use while + match).
Saque maior que o saldo: "Saldo Insuficiente". Valor negativo ou zero: "Valor inválido".
"""
"""
saldo = 500.00
while True:
    print("Menu: 1 saldo | 2 depósito | 3 saque | 4 sair (use while + match).")
    opcao = int(input("Digite uma opção: "))
    match opcao:
        case 1:
            print("Seu saldo é de:", saldo)
        case 2:
            deposito = float(input("Digite um valor para depositar: "))
            if deposito <= 0:
                print("Valor inválido")
            else:
                saldo = saldo + deposito
                print("Seu saldo é de:", saldo)
        case 3:
            saque = float(input("Digite um valor para sacar: "))
            if saque <= 0:
                print("Valor inválido")
            elif saque > saldo:
                print("Saldo Insuficiente")
            else:
                saldo = saldo - saque
                print("Seu saldo é de:", saldo)
        case 4:
            print("Encerrado")
            break
        case _:
            print("Opção invalida")
"""


# ============================================================
#       P1. PROVA 1 (já feita - só refaça se errou algo)
# ============================================================
# No PAPEL, sem consultar, 1 hora. Os enunciados estão no seu ExerciciosFac.py (seção C). Acertou 3 ou 4: P1 resolvida, não volte mais nela. Errou alguma: refaça só essa se sobrar tempo.

#   - Q1: sentinela + filtro (múltiplos de 3): soma, média, maior e menor. Leia inteiros até digitar 0. No final: soma, média, maior e menor dos múltiplos de 3.
"""
soma = 0
cont = 0
maior = None
menor = None
while True:
    n = int(input("Número (0 para sair): "))
    if n == 0:
        break
    if n % 3 == 0:
        soma += n
        cont += 1
        if maior is None or n > maior:
            maior = n
        if menor is None or n < menor:
            menor = n
if cont > 0:
    print(soma, soma / cont, maior, menor)
else:
    print("Nenhum múltiplo de 3")
"""

#   - Q2: menu da cafeteria com match e troco. Menu da cafeteria: 1 Expresso (5.00), 2 Capuccino (7.50), 3 Macchiato (8.00). Leia a opção e o valor pago. Mostre o troco; se pago < preço: 'Saldo Insuficiente'; opção fora do menu (case _): 'Opção de bebida inválida'.
"""
opcao = int(
    input(
        "Menu da cafeteria: 1 Expresso (5.00), 2 Capuccino (7.50), 3 Macchiato (8.00). Escolha: "
    )
)
pago = float(input("Digite o valor para pagar: "))
preco = 0
match opcao:
    case 1:
        preco = 5.00
        print("Você escolheu: Expresso")
    case 2:
        preco = 7.50
        print("Você escolheu: Capuccino")
    case 3:
        preco = 8.00
        print("Você escolheu: Macchiato")
    case _:
        preco = None
        print("Opção de bebida inválida")
if preco is not None:
    if pago < preco:
        print("Saldo Insuficiente")
    else:
        troco = pago - preco
        print("Seu troco é:", troco)
"""

#   - Q3: contar espaços e letras 'A' percorrendo a frase. Leia uma frase e, percorrendo caractere por caractere, conte os espaços em branco e as letras 'A' (somente maiúscula).
"""
frase = input("Escreva uma frase: ")
contadorA = 0
contadorEsp = 0
for letra in frase:
    if letra == "A":
        contadorA += 1
    if letra == " ":
        contadorEsp += 1
print("Quantidade de letras A:", contadorA)
print("Quantidade de espaços:", contadorEsp)
"""

#   - Q4: senha com mínimo de 8 caracteres e um símbolo (_, - ou @). Peça uma senha até ter no mínimo 8 caracteres e um símbolo especial (_, - ou @; a solução aceita também #). Ao aceitar, mostre mensagem de sucesso.
"""
while True:
    senha = input("Digite uma senha: ")
    if len(senha) >= 8:
        if "_" in senha or "-" in senha or "@" in senha or "#" in senha:
            print("Senha cadastrada com sucesso!")
            break
        else:
            print("Falta 1 símbolo especial")
    else:
        print("A senha precisa ter no mínimo 8 caracteres")
"""

# ============================================================
#       B. LISTAS
# ============================================================
# Revise antes (suas anotações, seção 4): append, pop, remove, insert, index, count,
# sort, in, len/min/max/sum, fatiamento [a:b], for item in lista, for i in range(len(lista)).

"""
B2) Leia 6 números e guarde em uma lista (append dentro de um for). Mostre a lista,
o maior, o menor, a soma e a média (pode usar max, min, sum, len).
"""
"""
lista = []
for i in range(6):
    lista.append(int(input("Numero: ")))
print(
    lista,
    "Maior:",
    max(lista),
    "Menor:",
    min(lista),
    "Soma:",
    sum(lista),
    "Média:", sum(lista) / len(lista),
)
"""

"""
B3) Leia números inteiros até digitarem 0 (sentinela), guardando-os em uma lista.
No final mostre: quantos números foram lidos e uma nova lista só com os PARES.
"""
"""
lista = []
listap = []
while True:
    numero = int(input("Digite um numero: "))
    if numero == 0:
        break
    lista.append(numero)
for n in lista:
    if n % 2 == 0:
        listap.append(n)
print(
    "Foram lidos",
    len(lista),
    "numeros",
    " Lista original:",
    lista,
    " Lista de pares:",
    listap,
)
"""

"""
B4) Leia 5 notas e guarde em lista. Calcule a média e mostre quais notas estão
acima da média e quantas são.
"""
"""
notasL = []
contador = 0
for i in range(5):
    notasL.append(int(input("Digite sua nota: ")))
media = sum(notasL) / len(notasL)
for nota in notasL:
    if nota > media:
        print(nota, "acima da média")
        contador += 1
print("Média:", media)
print("Quantidade de notas acima da média:", contador)
"""


"""
B5) Dada a lista numeros = [4, 9, 2, 9, 7, 4, 9], leia um número do teclado e mostre:
se ele existe na lista (use in), quantas vezes aparece (count) e a posição da primeira
ocorrência (index). Se não existir, NÃO use index (dá erro!) -> mostre "Não encontrado".
"""
"""
numeros = [4, 9, 2, 9, 7, 4, 9]
numero = int(input("Digite um numero: "))
if numero in numeros:
    quantidade = numeros.count(numero)
    print(
        numero,
        "Está na lista e aparece",
        quantidade,
        "vezes, e a primeira ocorrência está na posição:",
        numeros.index(numero),
    )
else:
    print(numero, "Não encontrado")
"""

"""
B7) Lista de compras com menu (while + match):
1 incluir item | 2 remover item | 3 listar | 4 sair.
Ao remover, se o item não existir, mostre "Item não encontrado".
Ao listar, mostre o número de cada item (use enumerate) e o total de itens.
"""
"""
lista = []
while True:
    escolha = int(
        input(
            "Lista de compras: 1 incluir item | 2 remover item | 3 listar | 4 sair. Escolha: "
        )
    )
    match escolha:
        case 1:
            lista.append(input("O que deseja adicionar? "))
            print("Item adicionado!")
        case 2:
            item = input("O que deseja remover? ")
            if item in lista:
                lista.remove(item)
                print("Item removido!")
            else:
                print("Item não encontrado.")
        case 3:
            for numero, item in enumerate(lista, start=1):
                print(numero, "-", item)
            print("Total de itens:", len(lista))
        case 4:
            print("Saindo...")
            break
        case _:
            print("Opção inválida!")
"""

"""
B8) Leia 6 números. Mostre a lista em ordem crescente, em ordem decrescente
e os 3 MAIORES valores (dica: sort decrescente + fatiamento [:3]).
"""
"""
lista = []
for i in range(6):
    lista.append(int(input("Digite um número: ")))
lista.sort()
print("Crescente:", lista)
lista.sort(reverse=True)
print("Decrescente:", lista)
print("3 maiores:", lista[:3])
"""

"""
B10) Duas listas paralelas: leia o nome e a nota de 5 alunos (nomes[i] corresponde a notas[i]).
Mostre o nome do aluno de maior nota e a média da turma.
(Dica: use notas.index(max(notas)) para achar a posição.)
"""
"""
nomes = []
notas = []
for i in range(5):
    nomes.append(input("Digite seu nome: "))
    notas.append(float(input("Digite sua nota: ")))

indice = notas.index(max(notas))
media = sum(notas) / len(notas)
print(
    "Maior nota: ",
    notas.index(max(notas)),
    "Do aluno: ",
    nomes[indice],
    "Média da turma: ",
    media,
)
"""

"""
B12) Fila de atendimento (FIFO: append + pop(0)):
Menu: 1 chegar (digita o nome) | 2 atender (remove o primeiro e mostra quem foi) | 3 mostrar fila | 4 sair.
Se tentar atender com a fila vazia: "Ninguém na fila".
"""
"""
fila = []
while True:
    opção = int(
        input(
            "Fila de atendimento: Menu: 1 chegar | 2 atender | 3 mostrar fila | 4 sair: "
        )
    )
    match opção:
        case 1:
            fila.append(input("Digite seu nome: "))
        case 2:
            if len(fila) > 0:
                print("Atender:", fila[0])
                fila.pop(0)
            else:
                print("Ninguém na fila")
        case 3:
            print("Fila:", fila)
        case 4:
            break
        case _:
            print("Opção inválida")
"""

# ============================================================
#       C. FUNÇÕES - LISTA DO PROFESSOR (sem recursão)
# ============================================================
# Revise antes: def nome(parametros): ... return valor | chamada | valor padrão.
# return DEVOLVE o valor (quem chamou usa/imprime) | print só mostra.
# Variável criada DENTRO da função não existe fora dela.
# Padrão: funções definidas em cima, programa principal embaixo lê, chama e imprime.

"""
Prof. 1) Saudações
Escreva uma função chamada saudacao que recebe um nome como parâmetro e imprime
"Olá, [nome]!". Teste a função com diferentes nomes.
"""
"""
def saudacao(nome): # Define uma função chamada saudacao que recebe um parâmetro chamado nome.
    print(f"Olá, {nome}!") # Utiliza o valor recebido para montar e imprimir a mensagem.

saudacao("Maurício") # Chama a função e passa "Maurício" como argumento.
saudacao("Amanda")
saudacao("João")
"""

"""
Prof. 2) Soma Simples
Crie uma função chamada soma que recebe dois números como parâmetros e retorna a soma
deles. Teste a função com diferentes pares de números.
(Extra: dê valor padrão 0 ao segundo parâmetro e teste soma(5).)
"""
"""
def soma(a, b):
    return a + b

resultado = soma(2, 4)
print(resultado)
"""

"""
Prof. 3) Verificação Par ou Ímpar
Elabore uma função chamada verifica_par que recebe um número inteiro e retorna True
se o número for par e False se for ímpar. No programa principal, use o retorno para
mostrar "Par" ou "Ímpar".
"""
"""
# CORRIGIDO: a função deve RETORNAR True/False; quem imprime é o programa principal.
def verifica_par(a):
    return a % 2 == 0

numero = int(input("Digite um numero: "))
if verifica_par(numero):
    print("Par")
else:
    print("Ímpar")
"""

"""
Prof. 4) Fatorial
Crie uma função chamada fatorial que recebe um número inteiro não negativo e retorna
o fatorial desse número. Lembre-se que o fatorial de 0 é 1.
"""
# Fatorial: 5! = 5*4*3*2*1 = 120 e 0! = 1. É só um acumulador que começa em 1 e
# multiplica por 1, 2, ..., n (mesmo padrão do L1). Faça depois da revisão.

"""
Prof. 5) Números Primos
Escreva uma função chamada eh_primo que recebe um número inteiro e retorna True se o
número for primo e False caso contrário.
(Dica: primo = numero > 1; teste os divisores de 2 até numero - 1;
se algum der resto 0, primo = False e break.)
"""
"""
def eh_primo(n):
    primo = n > 1
    for i in range(2, n):
        if n % i == 0:
            primo = False
            break
    return primo
print(eh_primo(5))
"""

"""
Prof. 6) Contagem de Vogais
Desenvolva uma função chamada conta_vogais que recebe uma string e retorna o número
de vogais (a, e, i, o, u) presentes na string.
"""
"""
# CORRIGIDO: faltava o return (sem ele a função devolve None).
def conta_vogais(v):
    contador = 0
    for i in v:
        if i.lower() in "aeiou":
            contador += 1
    return contador

print(conta_vogais("Banana"))
"""

"""
Prof. 9) Palíndromo
Elabore uma função chamada eh_palindromo que recebe uma string e retorna True se a
string for um palíndromo (lê-se igual de trás para frente) e False caso contrário.
Ignore espaços e diferenças entre maiúsculas e minúsculas.
(Dica: texto.lower() deixa tudo minúsculo e texto.replace(" ", "") tira os espaços.)
"""
"""
def eh_palindromo(s):
    s = s.lower().replace(" ", "")
    palavra_invertida = s[::-1]
    if s == palavra_invertida:
        return True
    else:
        return False
print(eh_palindromo("A base do teto desaba"))
"""


"""
Prof. 16) Inverter String
Desenvolva uma função chamada inverter_string que recebe uma string e retorna a mesma
string invertida.
"""
"""
def inverter_string(s):
    return s[::-1]
print(inverter_string("String Invertida"))
"""

"""
Prof. 15) Lista de Números Pares
Escreva uma função chamada lista_pares que recebe uma lista de números e retorna uma
nova lista contendo apenas os números pares.
"""
"""
# CORRIGIDO: a função cria a própria lista e RETORNA (nada de lista global fora dela).
def lista_pares(li):
    pares = []
    for i in li:
        if i % 2 == 0:
            pares.append(i)
    return pares

print(lista_pares([1, 2, 3, 4, 5, 6, 7]))
"""


"""
Prof. 17) Média Aritmética
Crie uma função chamada media que recebe uma lista de números e retorna a média
aritmética desses números.
"""
"""
# CORRIGIDO: return no lugar de print (e a lista vazia daria divisão por zero: trate se precisar).
def media(li):
    return sum(li) / len(li)

print(media([5, 2, 3, 4, 7, 6, 8]))
"""

"""
Prof. 18) Números Primos até N
Escreva uma função chamada numeros_primos_ate que recebe um número n e retorna
uma lista com todos os números primos até n. (Reaproveite a eh_primo do Prof. 5.)
"""
"""
def numeros_primos_ate(n):
    primos = []
    for numero in range(2, n + 1):
        eh_primo = True
        for i in range(2, numero):
            if numero % i == 0:
                eh_primo = False
                break
        if eh_primo:
            primos.append(numero)
    return primos
print(numeros_primos_ate(10))
"""


"""
Prof. 19) Substituir Vogais
Elabore uma função chamada substituir_vogais que recebe uma string e um caractere.
A função deve substituir todas as vogais da string pelo caractere fornecido e retornar
a nova string.
"""

"""
Prof. 20) Juntar Listas
Crie uma função chamada juntar_listas que recebe duas listas e retorna uma única lista
contendo os elementos de ambas, sem duplicatas.
"""


# ============================================================
#   TREINO FINAL - PROVA SÁBADO (DIA 28)
#   Só o que fazer em cada dia. Escreva no PAPEL, do zero, sem consultar.
# ============================================================
#
# MOLDE DE RECURSÃO (copie no topo da folha):
#   1) CASO BASE: o caso mais simples (n == 0 | lista == [] | texto == "") -> return direto
#   2) MINHA PARTE: o que esta chamada faz com n, lista[0] ou texto[0]?
#   3) DELEGO O RESTO: chame a própria função com algo MENOR (n - 1 | lista[1:] | texto[1:])
#      e combine com + (ou if/else). Sempre passe TODOS os parâmetros.
#
# Travou mais de 10 min? Escreva "# REFAZER" e passe para o próximo. Não empaque.


# ============================================================
#   DIA 26 (HOJE) - RECURSÃO  (~85 min)
# ============================================================

# ---- 0) TESTE DE MESA (10 min, no papel) ----
# Desenhe as chamadas de soma_recursiva([2, 4, 6]) empilhando e depois resolvendo de baixo para cima:
#   soma_recursiva([2, 4, 6]) -> 2 + soma_recursiva([4, 6])
#                             -> 4 + soma_recursiva([6])
#                             -> 6 + soma_recursiva([])  -> 0
# Depois resolva de baixo para cima: 6 + 0 = 6; 4 + 6 = 10; 2 + 10 = 12.

"""
1) SOMA DE 1 ATÉ N
Crie a função soma_ate(n). Ela recebe um número n e devolve 1 + 2 + ... + n.
Exemplo: soma_ate(4) devolve 10, porque 4 + 3 + 2 + 1 = 10.
  - Caso base (n == 0): devolve 0.
  - Senão: devolve n + soma_ate(n - 1).
"""
"""
def soma_ate(n):
    if n == 0:
        return 0
    else:
        return n + soma_ate(n - 1)
print(soma_ate(4))
"""

"""
2) SOMA DE UMA LISTA
Crie a função soma_recursiva(lista). Ela recebe uma lista e devolve a soma de todos os números.
Exemplo: soma_recursiva([2, 4, 6]) devolve 12.
Regras: sem for e sem while; a função chama ela mesma.
  - Caso base (lista vazia): devolve 0.
  - Senão: devolve o primeiro número (lista[0]) + a soma do resto (lista[1:]).
Programa principal: leia o salário de 5 funcionários numa lista, chame a função e mostre o total.
"""
"""
def soma_recursiva(lista):
    if lista == []:
        return 0
    else:
        return lista[0] + soma_recursiva(lista[1:])
lista = []
contador = 0
while True:
    if contador > 4:
        break
    else:
        contador += 1
        lista.append(int(input("Digite o salario dos funcionarios: ")))
print("Folha de pagamento total:", soma_recursiva(lista))
"""

"""
3) TAMANHO DE UMA LISTA (sem usar len)
Crie a função tamanho_lista(lista). Ela devolve quantos elementos a lista tem.
Exemplo: tamanho_lista([5, 8, 9]) devolve 3.
  - Caso base (lista vazia): devolve 0.
  - Senão: devolve 1 + tamanho_lista(lista[1:]).
"""
"""
def tamanho_lista(lista):
    if lista == []:
        return 0
    else:
        return 1 + tamanho_lista(lista[1:])
print(tamanho_lista([5, 8, 9]))
"""

"""
4) CONTAR UMA LETRA
Crie a função contar_letra(texto, letra). Ela devolve quantas vezes a letra aparece no texto.
Exemplo: contar_letra("banana", "a") devolve 3.
  - Caso base (texto vazio, ""): devolve 0.
  - Senão: olhe texto[0]. Se for igual à letra, é 1 + contar_letra(texto[1:], letra).
    Se for diferente, é só contar_letra(texto[1:], letra).
"""
"""
def contar_letra(texto, letra):
    if texto == "":
        return 0
    else:
        if texto[0] == letra:
            return 1 + contar_letra(texto[1:], letra)
        else:
            return contar_letra(texto[1:], letra)
print(contar_letra("banana", "a"))
"""

"""
5) EXISTE NA LISTA?
Crie a função existe_na_lista(lista, alvo). Ela devolve True se o alvo estiver na lista e False se não.
Exemplo: existe_na_lista([10, 20, 30], 20) devolve True; com alvo 5 devolve False.
  - Caso base (lista vazia): devolve False.
  - Senão: se lista[0] for igual ao alvo, devolve True.
    Senão, devolve existe_na_lista(lista[1:], alvo).
"""
"""
def existe_na_lista(lista, alvo):
    if lista == []:
        return False
    else:
        if lista[0] == alvo:
            return True
        else:
            return existe_na_lista(lista[1:], alvo)
print(existe_na_lista([10, 20, 30], 20))
"""

"""
6) INVERTER UMA LISTA
Crie a função inverter_recursivo(lista). Ela recebe uma lista e devolve uma lista nova, de trás para frente.
Exemplo: inverter_recursivo([1, 2, 3]) devolve [3, 2, 1].
  - Caso base (lista vazia): devolve [] (lista vazia).
  - Senão: devolve (o inverso do resto, lista[1:]) + [lista[0]]  <- com colchetes em volta.
"""
"""
def inverter_recursivo(lista):
    if lista == []:
        return []
    else:
        return inverter_recursivo(lista[1:]) + [lista[0]]
lista = [1, 2, 3]
print(inverter_recursivo(lista))
"""

"""
7) CONTAGEM REGRESSIVA
Crie a função contagem_regressiva(numero). Ela IMPRIME (não devolve) os números até 0 e depois "Fim!".
Exemplo: contagem_regressiva(3) imprime, um por linha: 3, 2, 1, 0, Fim!
  - Caso base (numero == 0): imprime 0 e depois "Fim!".
  - Senão: imprime o numero e chama contagem_regressiva(numero - 1).
"""
"""
def contagem_regressiva(numero):
    if numero == 0:
        print(numero)
        print("Fim!")
    else:
        print(numero)
        contagem_regressiva(numero - 1)
print(contagem_regressiva(3))
"""


# ---- 8) Últimos 10 min: digite tudo no computador, rode e confira os exemplos. ----

# SÓ SE SOBRAR TEMPO HOJE (são exercícios da lista de recursão do professor):
"""
EXTRA A) eh_palindromo(palavra) recursiva: se a primeira letra for igual à última, continue verificando
o miolo (palavra[1:-1]). Caso base: palavra com 0 ou 1 letra (len(palavra) <= 1) -> True.
Se a primeira for diferente da última -> False. Teste: eh_palindromo("radar") -> True
"""
"""
def eh_palindromo(palavra):
    if len(palavra) <= 1:
        return True
    elif palavra[0] == palavra[-1]:
        return eh_palindromo(palavra[1:-1])
    else:
        return False
print(eh_palindromo("radar"))
"""

"""
EXTRA B) imprimir_invertido(lista) recursiva: imprime os elementos de trás para frente, um por linha.
Caso base: lista vazia (não faz nada). A chamada recursiva (lista[1:]) vem ANTES do print de lista[0].
Teste: imprimir_invertido([1, 2, 3]) imprime 3, 2, 1
"""
"""
def imprimir_invertido(lista):
    if lista == []:
        return []
    else:
        return imprimir_invertido(lista[1:]) + [lista[0]]
print(imprimir_invertido([1, 2, 3]))
"""

# ============================================================
#   DIA 27 (SEXTA, VÉSPERA) - SIMULADO + CORREÇÃO  (~95 min)
# ============================================================
# 1) Faça as 3 questões abaixo no PAPEL, sem consultar, cronometrado (55 a 60 min).
# 2) Digite e corrija rodando (15 min). Anote cada erro.
# 3) Refaça no papel só o que errou e os "# REFAZER" de quinta (10 min).
# 4) 5 min: corrija o arquivo da lista de revisão que será entregue (veja abaixo).
# 5) Se sobrar tempo: releia as seções 5, 6 e 7 do Python_Resumo.py (10 min).
# Depois durma cedo. Nada de conteúdo novo.
#
# CORREÇÕES DA LISTA DE REVISÃO (para entregar):
#   - L6, L13 e L17: coloque o "f" antes das aspas nos prints que têm {resultado}, {total} etc.
#     (senão imprime as chaves literalmente). Exemplo: print(f"Posição {resultado}")
#   - L2: renomeie interlacar_listas para intercalar_listas (nome pedido no enunciado).

"""
SIMULADO Q1) [~25 min] Leia inteiros até digitar 0, guardando-os em uma lista.
Crie a função soma_multiplos_de_3(lista) que retorna a soma dos múltiplos de 3.
No programa principal mostre a lista, essa soma, o maior e o menor valor da lista.
Se a lista estiver vazia, mostre "Nenhum número informado".
"""
"""
li = []
def soma_multiplos_de_3(li):
    soma = 0
    if li == []:
        print("Nenhum numero informado")
        return 0
    for numero in li:
        if numero % 3 == 0:
            soma += numero
    return soma
while True:
    n = int(input("Digite numeros inteiros (0 para sair): "))
    if n == 0:
        break
    li.append(n)
print("Soma:", soma_multiplos_de_3(li), "Maior:", max(li), "Menor:", min(li))
"""

"""
SIMULADO Q2) [~20 min] Menu de uma sorveteria: 1 Casquinha (R$ 6.00) | 2 Milkshake (R$ 14.00) | 3 Sundae (R$ 11.50).
Crie a função calcula_troco(preco, pago) que retorna o troco, ou None se o valor for insuficiente.
Use match para definir o preço (case _ = "Opção inválida"). Mostre "Saldo Insuficiente"
quando a função retornar None.
"""
"""
def calcula_troco(preco, pago):
    if pago < preco:
        return
    else:
        troco = pago - preco
        return troco
opção = int(
    input(
        "Menu de uma sorveteria: 1 Casquinha (R$ 6.00) | 2 Milkshake (R$ 14.00) | 3 Sundae (R$ 11.50) Digite sua escolha: "
    )
)
pago = int(input("Digite o valor pago: "))

match opção:
    case 1:
        if calcula_troco(6.00, pago) == None:
            print("Saldo insuficiente para Casquinha")
        else:
            print("Troco:", calcula_troco())
    case 2:
        if calcula_troco(14.00, pago) == None:
            print("Saldo insuficiente para Milkshake")
        else:
            print("Troco:", calcula_troco())
    case 3:
        if calcula_troco(11.50, pago) == None:
            print("Saldo insuficiente para Sundae")
        else:
            print("Troco:", calcula_troco())
    case _:
        print("Opção inválida")
"""

"""
SIMULADO Q3) [~10 min] Crie a função RECURSIVA soma_pares(lista) que retorna a soma dos números pares
da lista (lista vazia retorna 0).
Teste: soma_pares([1, 2, 3, 4]) -> 6
"""
"""
def soma_pares(li):
    if li == []:
        return 0
    else:
        if li[0] % 2 == 0:
            return li[0] + soma_pares(li[1:])
        else:
            return soma_pares(li[1:])
li = [1, 2, 3, 4]
print(soma_pares(li))
"""

# ============================================================
#   DIA 28 (PROVA) - ESTRATÉGIA (leia 5 min antes de entrar)
# ============================================================
#   1) Leia a prova inteira. Comece pela questão que você mais domina.
#   2) Função: confira o NOME exato do enunciado, return (não print) e o que acontece com lista vazia.
#   3) Recursão: escreva o molde (caso base / minha parte / delego o resto) e só depois o código.
#   4) Travou numa questão? Escreva pelo menos a assinatura e o caso base (pode dar nota parcial) e siga.
#   5) Sobrou tempo? Faça um teste de mesa rápido de cada função com um exemplo pequeno.


# ============================================================
#   SÓ SE SOBRAR TEMPO NO DIA 27
# ============================================================
"""
EXTRA C) decimal_para_binario(n) recursiva: retorna uma STRING com o binário de n.
Caso base: n < 2 -> str(n). Senão: binário de n // 2 + str(n % 2). Teste: 6 -> "110"
"""
