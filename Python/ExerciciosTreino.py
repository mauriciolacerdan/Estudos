# ============================================================
#       TREINO PARA PROVA 2 - ALGORITMOS PYTHON (prova dia 25)
# ============================================================
# ÍNDICE
#   A.  Estilo P1 (feitos)             L.  REVISÃO OBRIGATÓRIA DO PROFESSOR (20 exercícios)  <- PRIORIDADE
#   P1. Prova 1 (feita)                S.  Simulados
#   B.  Listas (feitos)                R.  Recursividade (aquecimento)
#   C.  Funções do professor           D.  Funções extras      O. Opcionais
#
# TEMPO: 1 hora por dia = ~45 a 50 min de exercícios + ~10 min para conferir e corrigir.
# As estimativas "[~X min]" já contam tentar sozinho, rodar, testar e corrigir.
# No papel, conte ~1,5x esse tempo.
#
# PLANO (dia 17 ao dia 24) - PROVA DIA 25
#   Dia 17 (ter) -> reler as 4 correções da parte C (10 min: Prof. 3, 6, 15, 17 agora usam return)
#                   + L1, L3, L5, L10 ................................ ~45 min
#   Dia 18 (qua) -> L2, L4, L7 ....................................... ~50 min
#   Dia 19 (qui) -> L6, L8 ........................................... ~40 min
#   Dia 20 (sex) -> refazer R4 e R12 sem consultar (18) + L13, L14, L9  ~55 min
#   Dia 21 (sáb) -> L15, L16 ......................................... ~40 min
#                   (sobrou tempo? comece o L17)
#   Dia 22 (dom) -> L12, L18 ......................................... ~50 min
#   Dia 23 (seg) -> SIMULADO 1 (S1-Q1, Q2, Q4) no papel .............. 60 min
#   Dia 24 (ter) -> corrigir o simulado (15) + S1-Q3 (10) + refazer erros (25)
#                   + 5 min na seção 7 do Python_Resumo.py ........... 55 min
#   Dia 25 (qua) -> PROVA (nada de conteúdo novo)
#
# OS 4 DIFÍCEIS DA REVISÃO (L17, L19, L11, L20, nesta ordem): só entram se sobrar tempo
# (fim de semana com mais horas). Se não couberem, entregue sem eles e confira com o
# professor se aceita entrega parcial. A prova vale mais que esses 4.
#
# QUANDO TERMINAR A REVISÃO (ou se sobrar tempo em algum dia), faça do treino nesta ordem:
#   1) Simulado 1 (dia 23)           4) Prof. 19 e Prof. 20 (parte C)
#   2) R1, R2, R3 e R5 a R8          5) D1, D2, D3
#   3) Prof. 4 (fatorial)            6) Simulado 2 (seção S) e depois a parte O
# Nunca troque o Simulado 1 por exercício novo.
# ATRASOU? Corte: L20 -> L11 -> L19 -> L17 -> L12 -> L9. Não corte L1 a L8, L13 a L16, L18 e o Simulado 1.
#
# COMO ESTUDAR (todo dia)
#   1. 5 min: releia só o trecho do Python_Resumo.py do tema do dia.
#   2. Tente SEM olhar nada por 15 min. Passou de 2x o tempo estimado? Marque "# REFAZER",
#      peça ajuda (ou veja a dica) e siga em frente. Não empaque num exercício.
#   3. Escreva a solução embaixo do enunciado e TESTE rodando de verdade
#      (comente com """ ao terminar, como nos exercícios já feitos).
#   4. Nas funções: a função só calcula e RETORNA; quem lê (input) e imprime é o programa
#      principal. A lista do professor quase sempre diz "retorne": use return, não print.
#   5. Teste sempre os casos de borda: lista vazia, 1 elemento, valor que não existe.
#   6. Erros para vigiar: esquecer int()/float() no input, esquecer o break na sentinela,
#      dividir por zero, = no lugar de ==, index()/remove() sem testar "in",
#      print no lugar de return, usar lista global dentro da função,
#      recursão sem caso base ou sem diminuir o argumento.
#
# QUANDO TRAVAR (Python_Resumo.py)
#   sentinela, for/range, while ... seção 2   | strings ........ seção 3
#   listas e métodos ............... seção 4   | funções ........ seção 5
#   recursão ....................... seção 6   | erros comuns ... seção 7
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
# No PAPEL, sem consultar, 1 hora. Os enunciados estão no seu ExerciciosFac.py (seção C). Acertou 3 ou 4: P1 resolvida, não volte mais nela. Errou alguma: refaça só essa no dia 17.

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
#       L. REVISÃO OBRIGATÓRIA DO PROFESSOR (entregar até o dia da prova)
# ============================================================
# "Apenas Função" = só a função. "Função + Programa Principal" = função + código que lê e imprime.
# Os tempos "[~X min]" são estimativas. Os números (L1..L20) seguem a lista do professor.
# Regra de ouro: a função RETORNA; quem imprime é o programa principal.
# Caso de borda em todos: lista vazia e 1 elemento.
# Dica: se for trabalho entregue, escreva o seu código; use as dicas só para destravar.

# ================= DIA 17 =================
"""
L1) [~8 min] (Apenas Função) calcular_produto(lista): recebe uma lista de inteiros e retorna a
multiplicação de todos os elementos. Se a lista estiver vazia, retorna 0.
Dica: acumulador começa em 1 (não em 0!). Teste a lista vazia ANTES do laço.
Teste: [2, 3, 4] -> 24 | [] -> 0
"""

"""
L3) [~5 min] (Apenas Função) filtrar_positivos(lista): retorna uma NOVA lista só com os valores
maiores que zero (zero não entra), mantendo a ordem original.
Teste: [3, -1, 0, 7, -5] -> [3, 7]
"""

"""
L5) [~10 min] (Apenas Função) esta_ordenada_crescente(lista): retorna True se todos os elementos
estiverem ESTRITAMENTE em ordem crescente (iguais não valem) e False caso contrário.
Pare (return) assim que a condição for quebrada.
Dica: compare lista[i] com lista[i + 1] (range até len(lista) - 1); no 1º que NÃO for menor,
return False; o return True fica DEPOIS do laço.
Teste: [1, 3, 5] -> True | [1, 3, 3] -> False | [] e [7] -> True
"""

"""
L10) [~10 min] (Apenas Função) soma_cumulativa(lista): retorna uma lista do mesmo tamanho em que
cada posição i guarda a soma dos elementos de 0 até i.
Dica: um acumulador que soma cada elemento e é dado append a cada volta.
Teste: [1, 2, 3, 4] -> [1, 3, 6, 10]
"""

# ================= DIA 18 =================
"""
L2) [~18 min] (Função + Programa Principal) intercalar_listas(a, b): recebe duas listas e retorna
uma terceira com os elementos intercalados um a um.
Programa principal: lê 4 números para a primeira lista e 4 para a segunda, chama a função e
imprime o resultado.
Dica: for i in range(len(a)): append a[i] e depois b[i].
Teste: [1, 2, 3, 4] e [10, 20, 30, 40] -> [1, 10, 2, 20, 3, 30, 4, 40]
"""

"""
L4) [~20 min] (Função + Programa Principal) media_ponderada(notas, pesos): retorna a média
ponderada = soma(nota * peso) / soma(pesos).
Programa principal: um laço que pergunta quantas avaliações cadastrar; lê a nota e o peso de
cada uma, guarda nas listas, chama a função e mostra a média final formatada (2 casas).
Dica: percorra por índice (nota[i] combina com peso[i], como nas listas paralelas do B10).
Formatar: print(f"Média final: {media:.2f}")
Teste: notas [8, 6], pesos [2, 3] -> (16 + 18) / 5 = 6.80
"""

"""
L7) [~12 min] (Apenas Função) diferenca_simetrica(a, b): as duas listas não têm repetidos
internamente. Retorna uma nova lista com os elementos que estão em UMA das listas, mas não nas duas.
Dica: percorra a e pegue o que NÃO está em b; depois percorra b e pegue o que NÃO está em a.
Teste: [1, 2, 3] e [2, 3, 4] -> [1, 4]
"""

# ================= DIA 19 =================
"""
L6) [~20 min] (Função + Programa Principal) buscar_ultima_ocorrencia(lista, alvo): retorna o
índice da ÚLTIMA vez que o alvo apareceu, ou -1 se não existir.
Programa principal: while True lendo números até o usuário digitar "fim"; depois pede o alvo,
chama a função e informa a posição encontrada ou que o alvo não existe.
Dica (função): percorra de trás para frente (range(len(lista) - 1, -1, -1)) e retorne no 1º que bater.
Dica (principal): leia com texto = input(); compare com "fim" ANTES de converter com int().
Teste: [4, 9, 4, 7] e alvo 4 -> 2 | alvo 5 -> -1
"""

"""
L8) [~18 min] (Função + Programa Principal) rotacionar_lista(lista, k): desloca todos os elementos
k posições para a direita (os últimos voltam para o início) e retorna a lista rotacionada.
Programa principal: lê os números numa linha só (separados por espaço) e o valor de k, chama a
função e mostra o resultado.
Dica (função): fatiamento: os últimos k elementos vêm primeiro, depois o resto.
Cuidado com k = 0 e com k maior que o tamanho da lista (use k % len(lista)); lista vazia: devolva ela mesma.
Dica (principal): for x in input().split(): lista.append(int(x))
Teste: [1, 2, 3, 4, 5] com k = 2 -> [4, 5, 1, 2, 3]
"""

# ================= DIA 20 (antes: refazer R4 e R12 na parte R, sem consultar) =================
"""
L13) [~8 min] (Função + Programa Principal) soma_recursiva(lista): retorna a soma dos elementos
usando apenas chamadas a si mesma (sem for nem while).
Programa principal: cadastra o salário de 5 funcionários em uma lista, chama a função e imprime
a folha de pagamento total.
Dica: é o R4 (soma_lista). Caso base: lista vazia -> 0.
"""

"""
L14) [~10 min] (Apenas Função) inverter_recursivo(lista): retorna uma NOVA lista com os elementos
na ordem inversa, usando recursão.
Dica: caso base: lista vazia -> []. Inverta o resto (lista[1:]) e coloque lista[0] no final
(lembre: soma de listas usa [lista[0]], com colchetes).
Teste: [1, 2, 3] -> [3, 2, 1]
"""

"""
L9) [~20 min] (Apenas Função) contar_frequencias(lista): retorna DUAS listas: a primeira com os
itens únicos (sem repetição) e a segunda com quantas vezes cada item apareceu, na mesma posição
da primeira.
Dica: percorra a lista; se o item ainda não está em "unicos", dê append nele e, na lista de
contagens, append de lista.count(item). return unicos, contagens
Teste: [3, 5, 3, 3, 5, 8] -> ([3, 5, 8], [3, 2, 1])
"""

# ================= DIA 21 =================
"""
L15) [~18 min] (Função + Programa Principal) decimal_para_binario(n): função RECURSIVA que recebe
um inteiro positivo e retorna uma STRING com o binário, usando divisões sucessivas por 2.
Programa principal: while True; o usuário digita um número para converter; se digitar um número
negativo, mostra mensagem de encerramento e dá break.
Dica: o último dígito do binário é n % 2 e o resto é o binário de n // 2.
Caso base: n < 2 -> devolve str(n). Teste de mesa com n = 6 -> "110" (e n = 0 -> "0").
"""

"""
L16) [~20 min] (Apenas Função) multiplicacao_russa(a, b): função RECURSIVA. Divide A pela metade
(divisão inteira) e multiplica B por 2 repetidamente; o valor de B só entra na soma final quando
o A correspondente for ímpar.
Dica: caso base: a == 0 -> 0. Se a for ímpar: b + multiplicacao_russa(a // 2, b * 2);
se for par: só multiplicacao_russa(a // 2, b * 2).
Teste de mesa: multiplicacao_russa(13, 5) -> 65
"""

# ================= DIA 22 =================
"""
L12) [~25 min] (Apenas Função) busca_binaria(lista, alvo): lista previamente ORDENADA. Usando while,
divida pela metade para achar o alvo. Retorna o índice ou -1 se não estiver na lista.
Dica: inicio = 0, fim = len(lista) - 1; while inicio <= fim: meio = (inicio + fim) // 2;
se lista[meio] == alvo retorne meio; se alvo for maior, inicio = meio + 1; senão fim = meio - 1.
Teste de mesa no papel com [1, 3, 5, 7, 9, 11] e alvo 7, depois alvo 4.
"""

"""
L18) [~25 min] (Apenas Função) mesclar_listas(a, b): recebe duas listas já ordenadas
crescentemente e retorna uma terceira com todos os elementos, também ordenada, usando laços
(comparando as "cabeças" das listas a cada volta). Sem sort().
Dica: dois índices (i em a, j em b); while i < len(a) and j < len(b): coloque o menor e avance
só o índice dele. Depois do laço, o que sobrou de uma das listas é adicionado ao final.
Teste: [1, 4, 6] e [2, 3, 9] -> [1, 2, 3, 4, 6, 9]
"""

# ================= OS 4 DIFÍCEIS (só se sobrar tempo; nesta ordem) =================
"""
L17) [~25 min] (Função + Programa Principal) contar_caminhos(m, n): função RECURSIVA. Um robô está
no canto superior esquerdo de um grid M x N e quer chegar ao inferior direito, andando só para
a direita ou para baixo. Retorna a quantidade de caminhos.
Programa principal: pede as dimensões (linhas e colunas), chama a função e mostra algo como:
"Para um grid 3x3, o robô tem X caminhos possíveis."
Dica: caso base: se só há 1 linha ou 1 coluna, existe 1 caminho. Senão, some os caminhos de quem
"desce" (m - 1, n) com os de quem "vai à direita" (m, n - 1). É a mesma lógica do Fibonacci (R9).
Teste: 3x3 -> 6
"""

"""
L19) [~25 min] (Apenas Função) achatar_lista(lista): função RECURSIVA que recebe uma lista com
vários níveis de profundidade e retorna uma lista única com todos os valores.
Exemplo: [1, [2, [3, 4]], 5] -> [1, 2, 3, 4, 5]
Dica: percorra os itens; se type(item) is list, junte com achatar_lista(item); senão, append.
"""

"""
L11) [~30 min] (Função + Programa Principal) encontrar_sublistas(lista, alvo): lista de inteiros
positivos. Imprime todas as sequências contínuas cuja soma seja exatamente o alvo.
Programa principal: caixa registradora; o usuário digita o valor de várias transações até 0;
depois digita o valor de auditoria (o alvo); o programa mostra as sequências que batem.
Dica: dois laços: o de fora escolhe onde começa (i); o de dentro soma lista[j] a partir de i;
se a soma == alvo, imprima lista[i:j + 1]; se passar do alvo, dê break (todos são positivos).
Teste: [1, 2, 3, 4, 5] e alvo 9 -> [2, 3, 4] e [4, 5]
"""

"""
L20) [~40 min] (Função + Programa Principal) gerar_permutacoes(lista): função RECURSIVA que recebe
uma lista de N elementos únicos e IMPRIME todas as permutações (não retorna nada).
Programa principal: pede uma palavra de 3 ou 4 letras distintas, converte em lista de caracteres
(list(palavra)), passa à função e mostra todos os anagramas.
Dica: gerar_permutacoes(restantes, atual=[]). Caso base: restantes vazia -> imprime atual.
Senão: para cada elemento, adicione-o a atual, chame com os restantes (sem ele) e desfaça.
Faça o teste de mesa com ['a', 'b'] antes de tentar com 3 letras.
"""


# ============================================================
#       S. SIMULADOS (no PAPEL, sem consultar nada)
# ============================================================

# ---------- SIMULADO 1 (DIA 23) - 60 min: faça Q1, Q2 e Q4 ----------
# A Q3 fica para o dia 24 junto com a correção. Estourou o tempo? Anote quanto passou e siga.
"""
S1-Q1) [~25 min] Leia inteiros até digitar 0, guardando-os em uma lista.
Crie a função soma_multiplos_de_3(lista) que retorna a soma dos múltiplos de 3.
No programa principal mostre a lista, essa soma, o maior e o menor valor da lista.
Se a lista estiver vazia, mostre "Nenhum número informado".
"""

"""
S1-Q2) [~20 min] Menu de uma sorveteria: 1 Casquinha (R$ 6.00) | 2 Milkshake (R$ 14.00) | 3 Sundae (R$ 11.50).
Crie a função calcula_troco(preco, pago) que retorna o troco, ou None se o valor for insuficiente.
Use match para definir o preço (case _ = "Opção inválida"). Mostre "Saldo Insuficiente"
quando a função retornar None.
"""

"""
S1-Q3) [~10 min] (dia 24) Leia uma frase. Crie a função conta_caracteres(frase) que retorna DOIS valores:
quantidade de espaços e quantidade de letras 'O' (maiúsculas). Mostre os dois no programa principal.
(Dica: return a, b  e  x, y = funcao(...))
"""

"""
S1-Q4) [~10 min] Crie a função RECURSIVA soma_pares(lista) que retorna a soma dos números pares
da lista (lista vazia retorna 0).
Chamada: soma_pares([1, 2, 3, 4])  ->  6
"""

# ---------- SIMULADO 2 (EXTRA - só se terminar tudo antes) - ~55 min: Q1, Q3 e Q4 ----------
"""
S2-Q1) [~20 min] Leia idades até digitarem 99 (guarde em uma lista). Crie a função
conta_faixas(lista) que retorna quantos têm menos de 21 e quantos têm mais de 50.
Mostre a média das idades e esses dois totais (lista vazia: não calcule a média).
"""

"""
S2-Q2) [~20 min] Caixa eletrônico com saldo inicial 1000.0 e menu: 1 saldo | 2 depósito | 3 saque | 4 sair.
Crie a função sacar(saldo, valor) que retorna o novo saldo, ou o mesmo saldo se não houver
saldo suficiente (o programa principal avisa "Saldo Insuficiente" comparando os valores).
"""

"""
S2-Q3) [~25 min] Lista de nomes com menu: 1 incluir | 2 alterar (mesma posição) | 3 excluir | 4 imprimir | 5 sair.
Crie a função existe(lista, nome) que retorna True/False e use-a antes de alterar ou excluir.
"""

"""
S2-Q4) [~10 min] Crie a função RECURSIVA contar_maiores(lista, limite) que retorna quantos
elementos da lista são maiores que o limite (lista vazia retorna 0).
Chamada: contar_maiores([5, 12, 8, 20], 10)  ->  2
"""



# ============================================================
#       R. RECURSIVIDADE
# ============================================================
# MOLDE (vale para todos):
#   1) CASO BASE: qual é o caso mais simples? (0, lista vazia "[]", texto vazio "")
#      -> if com return direto.
#   2) MINHA PARTE: o que esta chamada faz? (somar n, olhar lista[0], olhar texto[0])
#   3) DELEGO O RESTO: chame a própria função com algo MENOR
#      (n - 1 | lista[1:] | texto[1:]) e sempre com TODOS os parâmetros.
# Caso base compara com o tipo certo: 0 para número, [] para lista, "" para texto.
# "(Rec. N)" = nº do exercício na lista de RECURSÃO do professor (não confundir com "Prof. N" da
# lista de funções). Refaça sem consultar a solução antiga. R4 e R12 são aquecimento do dia 20.

"""
R1) (Rec. 2) Crie contagem_regressiva(numero) que imprime o número e chama a si mesma
com o anterior, até chegar a zero. No zero, imprima 0 e depois "Fim!".
Chamada: contagem_regressiva(3)  ->  3 2 1 0 Fim!  (um por linha)
"""

"""
R2) (Rec. 3) Crie multiplicar(a, b) que retorna a * b usando apenas soma (+).
Chamada: multiplicar(4, 3)  ->  12  (4 + 4 + 4)
"""

"""
R3) (Rec. 4) Crie potencia(base, expoente) recursiva.
Caso base: qualquer número elevado a 0 é 1.
Chamada: potencia(2, 4)  ->  16
"""

"""
R4) (Rec. 5) Crie soma_lista(lista) recursiva que retorna a soma dos elementos.
Use lista[0] e lista[1:].
Chamada: soma_lista([2, 4, 6, 8])  ->  20
"""

"""
R5) (Rec. 7) Crie contar_letra(texto, letra) recursiva que retorna quantas vezes a letra
aparece no texto.
Chamada: contar_letra("banana", "a")  ->  3
"""

"""
R6) (Rec. 8) Crie existe_na_lista(lista, alvo) recursiva que retorna True se o alvo
estiver na lista e False se não estiver.
Chamada: existe_na_lista([10, 20, 30], 20)  ->  True
"""

"""
R7) (Rec. 9) Crie eh_palindromo(palavra) recursiva: se a primeira letra for igual à última,
continue verificando o miolo (palavra[1:-1]). Retorna True ou False.
Chamada: eh_palindromo("radar")  ->  True
"""

"""
R8) (Rec. 10) Crie imprimir_invertido(lista) recursiva que imprime os elementos de trás
para frente, um por linha. A chamada recursiva vem ANTES do print.
Chamada: imprimir_invertido([1, 2, 3])  ->  3, 2, 1
"""

"""
R9) Fibonacci: crie fibonacci(n) recursiva que retorna o n-ésimo termo da sequência
0, 1, 1, 2, 3, 5, 8, ...  Casos base: fibonacci(0) = 0 e fibonacci(1) = 1.
Caso geral: fibonacci(n) = fibonacci(n - 1) + fibonacci(n - 2).
Chamada: fibonacci(6)  ->  8
"""

"""
R10) Soma dos dígitos: crie soma_digitos(n) recursiva que retorna a soma dos dígitos de n.
Dica: n % 10 é o último dígito e n // 10 é o número sem o último dígito.
Chamada: soma_digitos(1234)  ->  10
"""

"""
R11) Maior da lista: crie maior_lista(lista) recursiva que retorna o maior elemento
(a lista nunca vem vazia). Caso base: lista com 1 elemento.
Dica: compare lista[0] com o maior do restante.
Chamada: maior_lista([3, 9, 2])  ->  9
"""

"""
R12) Inverter texto: crie inverter_texto(texto) recursiva que retorna o texto invertido.
Dica: inverta o restante (texto[1:]) e coloque texto[0] no final.
Chamada: inverter_texto("abc")  ->  "cba"
"""



# ============================================================
#       D. FUNÇÕES EXTRAS (o que a lista do professor não cobre)
# ============================================================

"""
D1) Crie a função maior_valor(lista) que retorna o maior elemento SEM usar max().
(Comece com maior = lista[0] e percorra com for.) Teste com uma lista lida do teclado.
"""

"""
D2) Crie a função menor_maior(lista) que retorna DOIS valores: o menor e o maior elemento
da lista (sem usar min() e max(): percorra com for). No programa principal, leia 6 números
numa lista, faça  menor, maior = menor_maior(lista)  e mostre os dois.
(Dica: return menor, maior)
"""

"""
D3) Crie a função conta_pares_impares(lista) que retorna DOIS valores: quantos números
pares e quantos ímpares existem na lista. Leia 8 números numa lista e mostre os dois
totais no programa principal.
(Dica: pares, impares = conta_pares_impares(lista))
"""


# ============================================================
#       O. OPCIONAIS (só se sobrar tempo, nesta ordem)
# ============================================================
# Rápidos (2 a 5 min cada): Prof. 11, 12, 13, 14. Médios: C5, C9, Prof. 7, D6. Difícil: Prof. 8.
# Prof. 10 (dicionário): só faça se o professor confirmar que cai na P2.

"""
A18) Leia uma nota entre 0 e 10 repetindo até ser válida ("Entrada inválida" e pede de novo).
Faça isso para 3 notas e depois mostre a média.
"""

"""
Prof. 11) Área do Círculo
Escreva uma função chamada area_circulo que recebe o raio de um círculo e retorna a
área. Use a fórmula: area = pi * raio ** 2  (use import math e math.pi).
"""

"""
Prof. 12) Potência
Crie uma função chamada potencia que recebe dois números, a base e o expoente, e
retorna o resultado da base elevada ao expoente.
"""

"""
Prof. 13) Comprimento da String
Elabore uma função chamada comprimento_string que recebe uma string e retorna o
comprimento dela (sem usar len(): conte percorrendo com for).
"""

"""
Prof. 14) Raiz Quadrada
Crie uma função chamada raiz_quadrada que recebe um número e retorna sua raiz
quadrada. Utilize a função math.sqrt().
"""

"""
C5) Crie a função media(n1, n2, n3) que retorna a média e a função situacao(media)
que retorna "Aprovado", "Recuperação" ou "Reprovado". Leia 3 notas e mostre a média e a
situação chamando as duas funções.
"""

"""
C9) Crie a função calcula_desconto(valor) com as regras:
compras >= 500: 20% | de 200 a 499.99: 10% | abaixo de 200: nenhum.
A função retorna o valor final. Leia valores até digitarem 0 e mostre o valor final de cada um.
"""

"""
Prof. 7) Fibonacci
Crie uma função chamada fibonacci que recebe um número inteiro n e retorna uma lista
com os n primeiros números da sequência de Fibonacci.
"""

"""
Prof. 8) Ordenação Personalizada
Escreva uma função chamada ordenar_lista que recebe uma lista de números e retorna a
lista ordenada em ordem crescente sem usar funções de ordenação prontas
(como sort() ou sorted()).
"""

"""
D6) Mini agenda com funções: crie incluir(agenda, nome), excluir(agenda, nome) e
consultar(agenda, nome) (esta retorna True/False). O programa principal tem o menu
(while + match) e só chama as funções. Opções: 1 incluir | 2 excluir | 3 consultar |
4 imprimir | 5 sair.
"""

"""
Prof. 10) Contagem de Palavras (DICIONÁRIO - só se cair na P2)
Crie uma função chamada conta_palavras que recebe uma string e retorna um dicionário
com a contagem de cada palavra que aparece na string. Considere palavras separadas
por espaços.
"""