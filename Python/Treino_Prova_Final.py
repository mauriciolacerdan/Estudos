# ============================================================
#   TREINO PARA A PROVA FINAL - ALGORITMOS PYTHON (sábado, 12/12)
#   Reúne o conteúdo da P1 (laços, if, match, strings) e da P2 (listas, funções, recursão)
#   Revisada contra TODO o material do professor (aulas, listas 1 e 2, revisão P1, funções, revisão P2)
# ============================================================
# COMO USAR
#   - Resolva no PAPEL primeiro (a prova é no papel), depois digite no computador e teste.
#   - Escreva sua solução no espaço "# --- sua solução ---" de cada exercício.
#   - NÃO abra o Gabarito_Prova_Final.py antes de tentar. Travou 10 min? Escreva "# REFAZER",
#     olhe só a dica e tente de novo. Só depois confira o gabarito.
#   - Só conta o que você escreveu do zero. Ler solução pronta não conta como estudo.
#   - Antes de escrever, monte uma tabela de teste: entrada | condição que vale | o que retorna/imprime.
#   - Errou algo? Anote no REGISTRO DE ERROS (no fim do arquivo) e refaça na sexta.
#
# ÍNDICE
#   1. DIAGNÓSTICO + COBERTURA DO MATERIAL DO PROFESSOR
#   2. COLINHA        3. PLANO (seg a sex)        4. EXERCÍCIOS        5. BLOCO EXTRA
#   6. AUTOTESTE DE TEORIA        7. REGISTRO DE ERROS


# ============================================================
#   1. DIAGNÓSTICO
# ============================================================
# O que a prova final deve cobrar (P1 + P2). A P1 foi 4 questões de código de 2,0 pontos:
#   P1: input + conversão, if/elif/else, match/case, while com sentinela, for/range,
#       strings percorridas letra a letra, validação (senha, faixa, tentativas), menus.
#   P2: listas (append, remove, pop, index, in, fatiamento), funções (return, parâmetros,
#       programa principal), recursão (caso base + passo recursivo).
#
# O QUE VOCÊ JÁ FAZ BEM (está nos seus arquivos):
#   - Sentinela com acumuladores (soma, contador, maior/menor começando em None).
#   - match com preço + troco, menus com while True + break (caixa eletrônico, compras, fila, agenda).
#   - Contar caracteres em string com for; listas simples; funções curtas com return correto
#     (conta_vogais, eh_palindromo, lista_pares, media, inverter_string já estão resolvidas e corrigidas).
#
# PONTOS FRACOS (com a evidência nos seus arquivos):
#   1) f-string sem o "f": 3 vezes no ExerciciosFac.py (itens 6, 13 e 17 da revisão).
#   2) Função mal chamada no programa principal (Simulado Q2): calcula_troco() sem argumentos e a
#      mesma função chamada duas vezes, com o match repetindo o bloco 3 vezes. O match só DEFINE o preço.
#   3) Lista vazia: no Simulado Q1 o programa chamava max(li) mesmo com a lista vazia.
#   4) print x return em recursão: imprimir_invertido devolvia lista; print(contagem_regressiva(3)) dá None.
#   5) Flag dentro de for (A17): "numero = False" no else apagava o True a cada letra.
#   6) Recursão feita pela IA (itens 11 a 20 da revisão) não conta como estudada.
#
# ------------------------------------------------------------
# COBERTURA DO MATERIAL DO PROFESSOR (o que foi checado e como está tratado)
# ------------------------------------------------------------
# Aula variáveis/tipos, if/elif/else, and/or/not, match/case ....... AUTOTESTE de teoria (sexta) + D3-2, D3-4
# Lista 1 (44 exercícios; vários repetidos):
#   17-21 (for/range: pares, soma, quadrados 15-200, soma de 100, divisíveis por 4) ... D3-1
#   22, 23, 33, 34/36, 38, 39, 42 (sentinelas) ................. já resolvidos (A1, A2, A3, P1 Q1) + Simulado S1-Q1
#   26 (quadrados perfeitos) ................................... D3-3
#   40/41 (validar entrada 1 a 4) ............................... D3-2 (validação com while)
#   32 (tipo de carro com consumo) ............................. mesmo padrão do D3-4 (match define valor)
#   1-16, 24, 25, 27-31, 35, 37, 43, 44 (cálculos e if simples) ... base; já dominado, sem treino extra
# Lista 2: 1 (maior, menor, soma, média) ..................... já resolvido (Fac)
#          2 (média com 3 faixas) ............................. D3-2
#          3, 5 (menu jogo, dobro até 0) ...................... já resolvidos (Fac, P1 padrões)
#          4, 6, 7, 8 (bissexto, letra e, múltiplos, invertida) ... já resolvidos (Fac)
# Revisão para prova P1 (5 itens) + Prova 1 Q1 a Q4 ........... já resolvidos; reforçados em D3-4, D3-5, S1
# Agenda telefônica ........................................... X14 (refazer do zero se sobrar tempo)
# Aulas 10 e 11 (listas e métodos) ............................ D1-5, D1-8, D3-6, S2-Q1 + AUTOTESTE
# Lista de funções (20) ....................................... D1-1 a D1-6; 1, 2, 3, 6, 9, 15, 16, 17 já feitos;
#                                                               11-14 em X4; 10 (dicionário) em X15 (baixa prioridade)
# Aula 13 (recursão: fatorial, inverter_texto, pilha de chamadas) . R1, R6 + aquecimento do dia 2
# Praticando Recursividade (10) ............................... R1-R8 + X13 (tamanho, existe, palíndromo)
# Exercício de sala (soma dos múltiplos de 3 até n) ........... R8 (atenção: o caso base da aula falha para n < 3)
# Revisão P2, itens 1 a 10 .................................... D1-7, D1-8, X5 a X9
# Revisão P2, itens 11 a 20 ................................... X10 a X12 (busca binária, mesclar, binário);
#                                                               11, 16, 17, 19, 20 são mais difíceis: só leia se sobrar tempo
# Atenção: as aulas usam type hints (def fatorial(n: int) -> int). Você não precisa escrevê-los na prova.
# O texto da Aula 10 cita busca binária, bubble sort e insertion sort: só nomes; nada indica cobrança de código.
#
# CAUSA PROVÁVEL de ir mal mesmo estudando: você leu e entendeu soluções, mas na prova precisa
# ESCREVER sozinho e sem consultar. Por isso o plano é 100% escrever, com cronômetro e simulados.

# MOLDE DE RECURSÃO (copie no topo da folha na prova)
#   1) CASO BASE: o caso mais simples (n == 0, lista == [], texto == "") -> return direto
#   2) MINHA PARTE: o que ESTA chamada faz com n, lista[0] ou texto[0]?
#   3) DELEGO O RESTO: chame a própria função com algo MENOR (n - 1 | lista[1:] | texto[1:])
#      e combine com + (ou com if/else).
#   Caso base com o tipo certo: 0 para número, [] para lista, "" para texto.
#   Somando listas: [lista[0]] com colchetes.

# CHECKLIST ANTES DE ENTREGAR CADA QUESTÃO (30 segundos)
#   [ ] Nome da função IGUAL ao enunciado?   [ ] return (e não print) onde pede "retorna"?
#   [ ] int()/float() em todo input numérico? [ ] f antes das aspas quando uso {}?
#   [ ] Lista vazia / divisão por zero tratadas? [ ] Chamei a função com os argumentos certos, UMA vez?
#   [ ] Recursão: tem caso base e o argumento diminui?  [ ] index()/remove() só depois de "in"?
#   [ ] range: o fim não é incluído (range(1, n + 1) vai até n)?
#   [ ] Limites de faixa (<, <=) conferidos com os valores da borda (ex.: 4 e 7)?


# ============================================================
#   2. COLINHA (use nos exercícios; confira que você sabe de cor)
# ============================================================
# f"Total: {valor:.2f}"      -> texto com variável; .2f = 2 casas decimais (f antes das aspas!)
# "texto " + str(numero)     -> concatenar texto com número exige str()
# texto.lower()  texto.upper()  texto.replace(" ", "")  texto.split()  c.isdigit()  c.isalpha()  c.isupper()
# import math (no topo do arquivo)   math.sqrt(16) -> 4.0    math.pi -> 3.14159...
# x is None / x is not None   (use para saber se a função devolveu None; não use "if not x",
#                              porque 0 também é "falso")
# return a, b  e depois  a, b = funcao()      (devolver e receber dois valores)
# copia = lista.copy()       (cópia de verdade; "copia = lista" aponta para a mesma lista)
# for i, item in enumerate(lista, start=1): print(i, item)
# Pilha: append + pop()      Fila: append + pop(0)
# Entrada com palavra de saída ("fim"): leia como texto, teste "fim", SÓ DEPOIS converta com int().


# ============================================================
#   3. PLANO (1 hora por dia, a partir de segunda)
# ============================================================
# SEG 07/12 - FUNÇÕES E LISTAS (base)                                         ~60 min
#   8 min   Aquecimento: corrigir 3 erros seus (AQ1, AQ2, AQ3)
#   52 min  D1-1 a D1-8 (fatorial, fibonacci, vogais, juntar, ordenar, primos, crescente, última ocorrência)
#
# TER 08/12 - RECURSÃO (o ponto mais fraco)                                   ~60 min
#   10 min  Aquecimento (prever saídas, teste de mesa)
#   50 min  R1 a R8 (R9 e R10 são bônus)
#
# QUA 09/12 - ESTILO P1 + FUNÇÕES                                             ~60 min
#   D3-1 a D3-6 (for/range, validação + faixas, quadrados, match, calculadora, estoque)
#
# QUI 10/12 - SIMULADO 1 (valendo, como a prova)                              60 min
#   S1-Q1 a S1-Q5 no PAPEL, cronometrado, sem consultar nada. Corrija só na sexta.
#
# SEX 11/12 - CORREÇÃO + SIMULADO 2 + TEORIA                                  60 min
#   15 min  Corrija o Simulado 1 no computador e anote cada erro no REGISTRO DE ERROS
#   35 min  Simulado 2 (S2-Q1 a S2-Q3) no papel, cronometrado
#   10 min  Autoteste de teoria + releitura do molde de recursão e da checklist. Durma cedo.
#
# SÁB 12/12 - PROVA
#   Leia a prova inteira antes. Comece pelo que você domina. Escreva o molde no topo da folha.
#   Travou mais de 10 min numa questão? Pule e volte depois.
#
# BLOCO EXTRA (seção 5): use se sobrar tempo em algum dia ou se puder somar 30 a 40 min no domingo 06/12.
#   Ordem de prioridade: X5, X6, X7, X9, X10, X11, X12, X13, X14; X1 a X4 e X8 são curtos;
#   X15 só se o professor tiver passado dicionário em sala.
# Se perder um dia: não acumule. Corte o que for bônus e mantenha SEMPRE a recursão e os 2 simulados.


# ============================================================
#   4. EXERCÍCIOS
# ============================================================


# ------------------------------------------------------------
#   AQUECIMENTO (segunda, 8 min): corrija erros dos seus próprios códigos
# ------------------------------------------------------------

"""
AQ1) Estes 3 prints vieram dos seus arquivos e imprimem as chaves literalmente.
Reescreva-os corretamente (considere resultado = 3, linhas = 3, colunas = 3, total = 1234.5):

print("Última ocorrência encontrada na posição {resultado}.")
print("Para um grid {linhas}x{colunas}, o robô tem {resultado} caminhos possíveis.")
print("Total da folha: R$ {total:.2f}")
Saída esperada: ... posição 3. | Para um grid 3x3, ... 3 caminhos ... | Total da folha: R$ 1234.50
"""
# --- sua solução ---



"""
AQ2) Este trecho deveria dizer se a senha tem algum número, mas com "abc1def" diz que NÃO tem:

for caractere in senha:
    if caractere.isdigit():
        tem_numero = True   
    else:
        tem_numero = False

Explique em um comentário por que erra e reescreva corretamente (sem usar any()).
Leia a senha com input() e mostre "Tem número? True/False".
"""
# --- sua solução ---


"""
AQ3) Estas linhas têm 2 erros (um deles trava o programa). Descubra e reescreva o programa inteiro
para que a função seja chamada UMA vez, guardando o retorno numa variável:

def calcula_troco(preco, pago):
    if pago < preco:
        return None
    return pago - preco

match opcao:
    case 1:
        if calcula_troco(6.00, pago) == None:
            print("Saldo insuficiente")
        else:
            print("Troco:", calcula_troco())
    (... e o mesmo bloco repetido para os casos 2 e 3)

Cardápio: 1 Casquinha (R$ 6.00) | 2 Milkshake (R$ 14.00) | 3 Sundae (R$ 11.50).
Opção fora do menu: "Opção inválida". Dica: o match só define o preço.
Teste: opção 2 e pago 10 -> "Saldo Insuficiente"
"""
# --- sua solução ---



# ------------------------------------------------------------
#   DIA 1 (segunda): FUNÇÕES E LISTAS  (~52 min)
# ------------------------------------------------------------

"""
D1-1) [4 min] (Funções, ex. 4) Crie a função fatorial(n) que RETORNA o fatorial de n (n >= 0), com for.
5! = 5*4*3*2*1 = 120 e 0! = 1.
Programa principal: leia n e mostre, por exemplo, "5! = 120".
"""
# --- sua solução ---



"""
D1-2) [7 min] (Funções, ex. 7) Crie a função fibonacci(n) que RETORNA uma lista com os n primeiros
números da sequência (0, 1, 1, 2, 3, 5, 8, ...).
fibonacci(7) -> [0, 1, 1, 2, 3, 5, 8]  |  fibonacci(1) -> [0]  |  fibonacci(0) -> []
Dica: guarde os dois últimos valores em variáveis e atualize a cada volta.
"""
# --- sua solução ---
"""
def fibonacci(quantidade):
    a = 0
    b = 1
    li = []
    for i in range(quantidade):
        li.append(a)
        proximo = a + b
        a = b
        b = proximo
    return li
print(fibonacci(7))
"""

"""
D1-3) [5 min] (Funções, ex. 19) Crie a função substituir_vogais(texto, caractere) que RETORNA o texto
com todas as vogais (maiúsculas e minúsculas) trocadas pelo caractere.
substituir_vogais("Banana", "*") -> "B*n*n*"
Dica: comece com novo = "" e vá somando letra por letra.
"""
# --- sua solução ---
"""
def substituit_vogais(texto, caractere):
    novo = ""
    for i in texto:
        if i == "a" or i == "e" or i == "i" or i == "u":
            novo += caractere
        else:
            novo += i
    return novo
print(substituit_vogais("Banana", "*"))
"""

"""
D1-4) [6 min] (Funções, ex. 20) Crie a função juntar_listas(l1, l2) que RETORNA uma lista com os
elementos de ambas, sem repetidos, mantendo a ordem em que aparecem.
juntar_listas([1, 2, 3], [3, 4, 1]) -> [1, 2, 3, 4]
Dica: só faça append se o item "not in" a lista nova.
"""
# --- sua solução ---
"""
def juntar_listas(l1, l2):
    nova = []
    for i in l1:
        if nova.count(i) == 0:
            nova.append(i)
    for n in l2:
        if nova.count(n) == 0:
            nova.append(n)
    return nova
l1 = [1, 2, 3]
l2 = [3, 4, 1]
print(juntar_listas(l1, l2))
"""


"""
D1-5) [9 min] (Funções, ex. 8) Crie a função ordenar_lista(lista) que RETORNA a lista em ordem
crescente SEM usar sort() nem sorted(), e sem alterar a lista original.
ordenar_lista([5, 2, 9, 1, 5]) -> [1, 2, 5, 5, 9]
Dica: faça uma cópia (lista.copy()); enquanto a cópia não estiver vazia, pegue o menor valor (min),
adicione na lista nova e remova da cópia (remove).
"""
# --- sua solução ---
"""
def ordenar_lista(lista):
    li = lista.copy()
    nova = []
    while li:
        menor = min(li)
        nova.append(menor)
        li.remove(menor)
    return nova
print(ordenar_lista([5, 2, 9, 1, 5]))
"""


"""
D1-6) [8 min] (Funções, ex. 5 e 18) Crie eh_primo(n), que RETORNA True se n é primo e False caso contrário
(1 não é primo), e numeros_primos_ate(n), que RETORNA a lista de primos de 2 até n, REAPROVEITANDO eh_primo.
eh_primo(7) -> True | eh_primo(9) -> False | numeros_primos_ate(20) -> [2, 3, 5, 7, 11, 13, 17, 19]
Dica: primo = n > 1; teste divisores de 2 até n - 1; achou resto 0, primo = False e break.
"""
# --- sua solução ---
"""
def eh_primo(n):
    primo = n > 1
    for divisor in range(2, n):
        if n % divisor == 0:
            primo = False
            break
    return primo

def numeros_primos_ate(n):
    primos = []
    for numero in range(2, n + 1):
        if eh_primo(numero):
            primos.append(numero)
    return primos

print(eh_primo(7))
print(eh_primo(9))
print(numeros_primos_ate(20))
"""


"""
D1-7) [5 min] (Revisão P2, ex. 5) Crie esta_ordenada_crescente(lista), que RETORNA True se TODOS os
elementos estão em ordem ESTRITAMENTE crescente e False caso contrário, parando no primeiro que quebrar.
[1, 2, 3, 4] -> True | [1, 2, 2, 3] -> False | [] -> True
Atenção ao limite do range: compare lista[i] com lista[i + 1].
"""
# --- sua solução ---
"""
def esta_ordenada_crescente(lista):
    for i in range(len(lista) - 1):
        if lista[i] >= lista[i + 1]:
            return False
    return True
print(esta_ordenada_crescente([1, 2, 3, 4]))
print(esta_ordenada_crescente([1, 2, 2, 3]))
print(esta_ordenada_crescente([]))
"""

"""
D1-8) [8 min] (Revisão P2, ex. 6) Crie buscar_ultima_ocorrencia(lista, alvo), que RETORNA o índice da
ÚLTIMA vez que o alvo aparece, ou -1 se não existir.
Programa principal: em um while, leia números e guarde na lista até o usuário digitar a palavra "fim".
Depois leia o alvo, chame a função UMA vez e mostre a posição encontrada ou que o alvo não existe.
Teste: 5, 3, 5, 7, fim, alvo 5 -> posição 2
Cuidado: "fim" não vira número. Leia como texto, teste "fim" e só depois converta com int().
E use o f nas mensagens com {posicao}.
"""
# --- sua solução ---
"""
def buscar_ultima_ocorrencia(lista, alvo):
    posicao = -1
    for i in range(len(lista)):
        if lista[i] == alvo:
            posicao = i
    return posicao
numeros = []
while True:
    entrada = input("Digite um número ou 'fim' para encerrar: ")
    if entrada.lower() == "fim":
        break
    numeros.append(int(entrada))
alvo = int(input("Digite o número que deseja procurar: "))
posicao = buscar_ultima_ocorrencia(numeros, alvo)
if posicao != -1:
    print(f"O número {alvo} foi encontrado na posição {posicao}.")
else:
    print(f"O número {alvo} não existe na lista.")
"""


# ------------------------------------------------------------
#   DIA 2 (terça): RECURSÃO  (~60 min)
#   Primeiro leia o MOLDE lá de cima. Nada de olhar o código antigo da IA.
# ------------------------------------------------------------

"""
AQUECIMENTO DE RECURSÃO (10 min, no papel, sem rodar):
a) O que este programa imprime, linha por linha? (Inclua a última linha.)
def contagem(n):
    if n == 0:
        print("Fim!")
    else:
        print(n)
        contagem(n - 1)
print(contagem(2))

# imprime 2 e depois 1 ate "FIM!"

b) E este? Em que ordem saem os números e por quê?
def mostrar(n):
    if n == 0:
        return
    mostrar(n - 1)
    print(n)
mostrar(3)

# 3 depois 2 depois 1 depois ""

c) Teste de mesa de fatorial_rec(4) (n * fatorial_rec(n - 1), caso base n <= 1 -> 1): desenhe as
chamadas empilhando e resolva de baixo para cima.

d) Monte uma tabela (chamada | condição que vale | o que retorna) e resolva de baixo para cima:

def f(lista):
    if lista == []:
        return 0
    if lista[0] % 2 == 1:
        return 1 + f(lista[1:])
    return f(lista[1:])

def g(n):
    if n == 0:
        return ""
    return str(n) + g(n - 1)

def h(texto):
    if texto == "":
        return ""
    return h(texto[1:]) + texto[0]

f([3, 4, 5, 6])      g(3)      h("abc")

Depois rode tudo no computador para conferir suas previsões.
"""
# --- suas respostas (em comentário) ---




"""
R1) [4 min] fatorial_rec(n): fatorial RECURSIVO (sem for). fatorial_rec(5) -> 120, fatorial_rec(0) -> 1.
"""
# --- sua solução ---
"""
def fatorial_rec(n):
    if n == 0:
        return 1
    return n * fatorial_rec(n - 1)
print(fatorial_rec(5))
"""


"""
R2) [5 min] potencia(base, exp): base elevada a exp, RECURSIVA, sem usar ** (exp >= 0).
potencia(2, 4) -> 16  |  potencia(5, 0) -> 1
"""
# --- sua solução ---
"""
def potencia(base, exp):
    if exp == 0:
        return 1
    return base * potencia(base, exp - 1)
print(potencia(2, 4))
"""


"""
R3) [7 min] contar_pares(lista): RETORNA quantos números pares existem na lista (recursiva,
sem for/while/count). contar_pares([1, 2, 3, 4, 6]) -> 3  |  contar_pares([]) -> 0
Cuidado: são dois casos para lista[0] (par ou ímpar) e os dois chamam a função de novo.
"""
# --- sua solução ---
"""
def contar_pares(lista):
    if lista == []:
        return 0
    if lista[0] % 2 == 0:
        return 1 + contar_pares(lista[1:])
    else:
        return contar_pares(lista[1:])
print(contar_pares([1, 2, 3, 4, 6]))
"""


"""
R4) [8 min] Duas funções recursivas que IMPRIMEM (não retornam nada):
imprimir_lista(lista): imprime os elementos na ordem, um por linha.
imprimir_invertido(lista): imprime de trás para frente, um por linha.
Chame cada uma direto, sem print em volta (senão aparece "None"): imprimir_lista([1, 2, 3]) e
imprimir_invertido([1, 2, 3]).  Saída: 1 2 3 e depois 3 2 1 (um por linha).
Pergunta-chave: em cada função, o print vem ANTES ou DEPOIS da chamada recursiva?
"""
# --- sua solução ---
"""
def imprimir_lista(lista):
    if lista == []:
        return
    print(lista[0])
    imprimir_lista(lista[1:])
def imprimir_invertido(lista):
    if lista == []:
        return
    imprimir_invertido(lista[1:])
    print(lista[0])
imprimir_lista([1, 2, 3])
imprimir_invertido([1, 2, 3])
"""


"""
R5) [6 min] soma_digitos(n): RETORNA a soma dos dígitos de um inteiro positivo, recursiva.
soma_digitos(1234) -> 10  |  soma_digitos(7) -> 7
Dica: n % 10 é o último dígito e n // 10 é o número sem o último. Caso base: n == 0.
"""
# --- sua solução ---
"""
def soma_digitos(n):
    if n == 0:
        return 0
    return n % 10 + soma_digitos(n // 10)
print(soma_digitos(1234))
"""


"""
R6) [6 min] (exemplo da Aula 13) inverter_texto(texto): RETORNA o texto de trás para frente, recursiva
(sem [::-1]). inverter_texto("abc") -> "cba"  |  caso base: texto vazio.
"""
# --- sua solução ---
"""
def inverter_texto(texto):
    if texto == "":
        return ""
    return inverter_texto(texto[1:]) + texto[0]
print(inverter_texto("abc"))
"""


"""
R7) [5 min] (Praticando Recursividade, ex. 3) multiplicar(a, b): RETORNA a * b usando só soma (+),
recursiva. multiplicar(4, 3) -> 12 (4 + 4 + 4)  |  multiplicar(5, 0) -> 0
Dica: caso base b == 0; senão a + multiplicar(a, b - 1).
"""
# --- sua solução ---
"""
def multiplicar(a, b):
    if b == 0:
        return 0
    return a + multiplicar(a, b - 1)
print(multiplicar(4, 3))
"""


"""
R8) [6 min] (exercício de sala) soma_multiplos_de_3(n): RETORNA a soma de todos os múltiplos de 3
menores ou iguais a n, recursiva (n inteiro positivo).
soma_multiplos_de_3(10) -> 18 (3 + 6 + 9) | soma_multiplos_de_3(6) -> 9 | soma_multiplos_de_3(2) -> 0
Cuidado: se o caso base for "n == 3", chamar com n = 2 nunca para (passa por 0 e por números negativos).
Pense em um caso base que cubra TODOS os valores abaixo de 3.
"""
# --- sua solução ---
"""
def soma_multiplos_de_3(n):
    if n < 3:
        return 0
    if n % 3 == 0:
        return n + soma_multiplos_de_3(n - 1)
    else:
        return soma_multiplos_de_3(n - 1)
print(soma_multiplos_de_3(10))
print(soma_multiplos_de_3(6))
print(soma_multiplos_de_3(2))
"""


"""
R9) [bônus] maior_da_lista(lista): RETORNA o maior valor, recursiva, sem max().
maior_da_lista([3, 9, 2, 7]) -> 9
Dica: caso base com UM elemento. Calcule o maior do resto (lista[1:]) e compare com lista[0].
"""
# --- sua solução ---
"""
def maior_da_lista(lista):
    if len(lista) == 1:
        return lista[0]
    maior_resto = maior_da_lista(lista[1:])
    if lista[0] > maior_resto:
        return lista[0]
    else:
        return maior_resto
print(maior_da_lista([3, 9, 2, 7]))
"""


"""
R10) [bônus] fibonacci_rec(n): RETORNA o n-ésimo número da sequência, recursiva. fib(0)=0, fib(1)=1,
fib(6)=8. São DUAS chamadas somadas (n - 1 e n - 2). Caso base: n <= 1 -> retorna n.
"""
# --- sua solução ---
"""
def fibonacci_rec(n):
    if n <= 1:
        return n
    return fibonacci_rec(n - 1) + fibonacci_rec(n - 2)
print(fibonacci_rec(6))
"""




# ------------------------------------------------------------
#   DIA 3 (quarta): ESTILO PROVA 1 + FUNÇÕES  (~60 min)
# ------------------------------------------------------------

"""
D3-1) [8 min] (Lista 1, ex. 17 a 21) Com for + range, sem input, mostre:
a) os quadrados dos inteiros de 15 a 20, na mesma linha;
b) os números divisíveis por 4 menores que 30, na mesma linha;
c) a contagem regressiva de 5 até 1, na mesma linha;
d) a soma dos 100 primeiros inteiros (de 1 a 100).
Saída: 225 256 289 324 361 400 | 4 8 12 16 20 24 28 | 5 4 3 2 1 | 5050
Dica: print(x, end=" ") não pula linha; range(início, fim, passo) com o fim NÃO incluído.
"""
# --- sua solução ---
"""
def a(a, b):
    for i in range(a, b + 1):
        print(i * i, end=" ")
    return
a(15, 20)

def b(a, b):
    for i in range(a, b):
        if i % 4 == 0:
            print(i, end=" ")
    return
b(0, 30)

def c(a, b, c):
    for i in range(a, b, c):
        print(i, end=" ")
    return
c(5, 0, -1)

def d(a, b):
    ac = 0
    for i in range(a, b + 1):
        ac += i
    return ac
print(d(1, 100))
"""

"""
D3-2) [10 min] (Lista 2, ex. 2 + Lista 1, ex. 40) Leia matrícula (texto), nome e as notas P1 e P2.
Cada nota deve ser pedida DE NOVO enquanto estiver fora de 0 a 10 (mostrando "Nota inválida").
Calcule a média e classifique: abaixo de 4 "Reprovado" | de 4 até menos de 7 "Prova Final" | 7 ou mais "Aprovado".
Mostre numa linha só, CONCATENANDO com + e str(): Ana (123): média 7.0 - Aprovado
Teste: matrícula 123, nome Ana, P1 = 11 (inválida), 8, P2 = 6 -> média 7.0 - Aprovado
Confira os limites com 3.9, 4, 6.99 e 7 antes de entregar.
"""
# --- sua solução ---
"""
def notas(matricula, nome, p1, p2):
    media = (p1 + p2) / 2
    if media < 4:
        situacao = "Reprovado"
    elif media < 7:
        situacao = "Prova Final"
    else:
        situacao = "Aprovado"
    print(nome + " (" + matricula + "): média " + str(media) + " - " + situacao)
matricula = input("Digite sua matrícula: ")
nome = input("Digite seu nome: ")
while True:
    p1 = float(input("Digite sua nota na P1: "))
    if p1 < 0 or p1 > 10:
        print("Nota inválida")
    else:
        break
while True:
    p2 = float(input("Digite sua nota na P2: "))
    if p2 < 0 or p2 > 10:
        print("Nota inválida")
    else:
        break
notas(matricula, nome, p1, p2)
"""


"""
D3-3) [8 min] (Lista 1, ex. 26) Leia números inteiros até digitarem um valor <= 0.
Para cada número positivo, mostre se ele é quadrado perfeito (1, 4, 9, 16, 25...).
No final, mostre quantos quadrados perfeitos foram digitados.
Teste: 16, 15, 25, 0 -> 16 sim | 15 não | 25 sim | Quadrados perfeitos: 2
Dica: raiz = round(n ** 0.5) e confira se raiz * raiz == n.
"""
# --- sua solução ---
"""
contador = 0
while True:
    n = int(input("Digite um número: "))
    if n <= 0:
        break
    raiz = round(n ** 0.5)
    if raiz * raiz == n:
        print(n, "sim")
        contador += 1
    else:
        print(n, "não")
print("Quadrados perfeitos:", contador)
""" 


"""
D3-4) [10 min] Estacionamento. Menu: 1 Carro (R$ 5.00/h) | 2 Moto (R$ 3.00/h) | 3 Caminhão (R$ 8.00/h).
Leia o veículo e as horas. Use match para definir o valor da hora (case _ = "Veículo inválido").
Horas <= 0: "Horas inválidas". Total = valor da hora * horas; se ficou MAIS de 5 horas, 10% de desconto.
Mostre o total com 2 casas, ex.: Total: R$ 27.00
Teste: opção 1, 6 horas -> Total: R$ 27.00
"""
# --- sua solução ---
"""
opcao = int(input("Estacionamento Menu: 1 Carro (R$ 5.00/h) | 2 Moto (R$ 3.00/h) | 3 Caminhão (R$ 8.00/h)    Digite a opção: "))
horas = int(input("Digite as Horas: "))
match opcao:
    case 1:
        if horas <=0:
            print("Horas inválidas")
        elif horas > 5:
            total = 5.00 * horas
            total = total * 0.9
            print(f"Total: R$ {total:.2f}")
        else:
            total = 5.00 * horas
            print(f"Total: R$ {total:.2f}")
    case 2:
        if horas <=0:
            print("Horas inválidas")
        elif horas > 5:
            total = 3.00 * horas
            total = total * 0.9
            print(f"Total: R$ {total:.2f}")
        else:
            total = 3.00 * horas
            print(f"Total: R$ {total:.2f}")
    case 3:
        if horas <=0:
            print("Horas inválidas")
        elif horas > 5:
            total = 8.00 * horas
            total = total * 0.9
            print(f"Total: R$ {total:.2f}")
        else:
            total = 8.00 * horas
            print(f"Total: R$ {total:.2f}")
    case _:
        print("Veículo inválido")
"""


"""
D3-5) [10 min] Crie a função calculadora(a, b, op) que usa match na operação (+, -, *, /) e RETORNA o
resultado; para divisão por zero ou operação inválida, retorna None.
Programa principal: em loop, leia a operação (ou "sair" para encerrar), depois a e b (float), chame a
função UMA vez e mostre "Resultado: ..." ou "Operação inválida ou divisão por zero".
Pegadinha: 4 - 4 é 0, que é válido. Compare com "is None", nunca com "if not resultado".
"""
# --- sua solução ---
"""
def calculadora(a, b, op):
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            if b == 0:
                return None
            return a / b
        case _:
            return None

while True:
    op = input("Digite a operação (+, -, *, /) ou 'sair' para encerrar: ")
    if op.lower() == "sair":
        print("Calculadora encerrada.")
        break
    a = float(input("Digite o primeiro valor: "))
    b = float(input("Digite o segundo valor: "))
    resultado = calculadora(a, b, op)
    if resultado is None:
        print("Operação inválida ou divisão por zero")
    else:
        print("Resultado:", resultado)
"""


"""
D3-6) [14 min] Estoque com DUAS listas paralelas (produtos[i] corresponde a quantidades[i]).
Menu em while + match: 1 Cadastrar (nome e quantidade) | 2 Vender | 3 Listar | 4 Sair.
  - Vender: peça o nome; se não existir, "Produto não encontrado"; se existir, peça a quantidade;
    se for maior que o estoque, "Estoque insuficiente"; senão desconte do estoque.
  - Listar: mostre "1 - arroz : 10" para cada produto e depois "Total de produtos: N".
  - Opção fora do menu: "Opção inválida".
Cuidado: use "in" antes de index().
"""
# --- sua solução ---
"""
produtos = ["Sabonete", "Agua", "Pasta de Dente", "Arroz"]
quantidades = [4, 6, 7, 8]
while True:
    opcao = int(input(
        "\n1 Cadastrar | 2 Vender | 3 Listar | 4 Sair\n"
        "Digite a opção desejada: "
    ))
    match opcao:
        case 1:
            nome = input("Digite o nome do produto: ")
            quantidade = int(input("Digite a quantidade: "))
            produtos.append(nome)
            quantidades.append(quantidade)
            print("Produto cadastrado!")
        case 2:
            nome = input("Digite o produto que deseja comprar: ")
            if nome in produtos:
                posicao = produtos.index(nome)
                quantidade = int(input("Digite a quantidade desejada: "))
                if quantidade > quantidades[posicao]:
                    print("Estoque insuficiente")
                elif quantidade <= 0:
                    print("Quantidade inválida")
                else:
                    quantidades[posicao] -= quantidade
                    print("Venda realizada!")
                    print("Estoque restante:", quantidades[posicao])
            else:
                print("Produto não encontrado")
        case 3:
            for i in range(len(produtos)):
                print(i + 1, "-", produtos[i], ":", quantidades[i])
            print("Total de produtos:", len(produtos))
        case 4:
            print("Saindo...")
            break
        case _:
            print("Opção inválida")
"""


# ------------------------------------------------------------
#   SIMULADO 1 (quinta): 60 MIN, NO PAPEL, SEM CONSULTAR NADA, CRONOMETRADO
#   Escreva o molde de recursão no topo da folha. Leia tudo antes de começar.
# ------------------------------------------------------------

"""
S1-Q1) [~15 min] Leia temperaturas (float) até digitarem -999 (o -999 não conta), guardando-as
numa lista. Crie a função analisar(lista) que RETORNA a média, a maior, a menor e quantas
temperaturas ficaram ACIMA de 30. No programa principal, se a lista estiver vazia mostre
"Nenhuma temperatura informada"; senão mostre a quantidade lida e os valores retornados.
Teste: 25, 32, 31.5, 20, -999 -> Quantidade: 4 | Média: 27.1 Maior: 32.0 Menor: 20.0 | Acima de 30: 2
"""
# --- sua solução ---
"""
li = []
def analisarlista(li): #Quando fiz essa função no papel eu cometi o erro de colocar ela depois do programa principal
    if li == []:
        print("Nenhuma temperatura informada.")
        return
    media = 0
    maior = 0
    menor = 0
    acima = 0
    total = 0
    for numero in li:
        total = total + numero
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
        if numero > 30:
            acima = acima + 1
    media = total / len(li)
    print("Média: ", media, "Maior: ", maior, "Menor: ", menor, "Acima de 30: ", acima)
while True:
    temperatura = float(input("Digite as temperaturas"))
    if temperatura == -999:
        break
    li.append(temperatura)
analisarlista(li)
# Não esta totalmente certo mas depois eu aprendi como podia ter feito melhor.
"""


"""
S1-Q2) [~15 min] Pastelaria. 1 Carne (R$ 7.00) | 2 Queijo (R$ 6.50) | 3 Frango (R$ 7.50).
Use match para definir o preço (case _: "Opção inválida"). Leia a quantidade e o valor pago.
Crie a função calcular_troco(total, pago) que retorna o troco, ou None se pago < total.
Mostre "Saldo Insuficiente" quando vier None; senão "Total: R$ X | Troco: R$ Y" com 2 casas.
Chame a função UMA vez e guarde o retorno.
Teste: opção 2, quantidade 3, pago 20 -> Total: R$ 19.50 | Troco: R$ 0.50
"""
# --- sua solução ---
"""
def calcular_troco(preço, troco, pago):
    if pago < preço:
        return
    else:
        troco = pago - preço
        return troco
opção = int(input(" Pastelaria. 1 Carne (R$ 7.00) | 2 Queijo (R$ 6.50) | 3 Frango (R$ 7.50)"))
pago = int(input("Digite o valor pago: "))
preço = 0
troco = 0
match opção:
    case 1:
        preço = 7.00
    case 2:
        preço = 6.50
    case 3: 
        preço = 7.50
    case _:
        ("Opção Invalida")
calcular_troco(preço, troco, pago)
print("Preço: ", preço, "Troco: ", troco)
# Sei que esqueci de fazer algumas coisas mas como eu disse no papel é mais complicado.
"""



"""
S1-Q3) [~10 min] Crie a função senha_forte(senha) que RETORNA True se a senha tem no mínimo 8 caracteres, pelo menos um dígito e pelo menos uma letra maiúscula (use isdigit e isupper), e False caso contrário. Programa principal: dê no máximo 3 tentativas (for + break). Ao acertar: "Senha aceita".
A cada erro mostre quantas tentativas restam. Errou as 3: "Cadastro bloqueado".
Teste: "abc", "abcdefgh1", "Abcdefg1" -> fraca (restam 2), fraca (restam 1), Senha aceita
"""
# --- sua solução ---
"""
def senha_forte(senha, contador):
    if len(senha) < 8:
        print("Precisa ter 8 caracteres")
        contador =+ 1
        return contador
    if not any(c.isdigit() for c in senha): # essa parte de insdigit e insupper eu tive que consultar na internet pois nao esta na materia
        print("Precisa ter um digito")
        contador =+ 1
        return contador 
    if not any(c.isupper() for c in senha):
        print("Precisa ter uma letra maiuscula")
        contador =+ 1
        return contador
    print("Senha aceita")
    return 1
while True:
    senha = input("Digite uma senha: ")
    contador = 0
    if senha_forte(senha, contador) == 1: #Isso eu so descobri testando o codigo no pc
        break
    if contador > 3:
        print("Cadastro bloqueado")
        break
"""



"""
S1-Q4) [~10 min] Crie a função RECURSIVA contar_ocorrencias(lista, alvo) que retorna quantas vezes
o alvo aparece na lista (sem for, while ou count). Programa principal: leia inteiros até 0 numa
lista, leia o alvo e mostre "O número X aparece N vez(es)" usando f-string.
Teste: lista 3, 7, 3, 3 e alvo 3 -> O número 3 aparece 3 vez(es)
"""
# --- sua solução ---
# Fiz com ajuda da IA
"""
def contar_ocorrencias(lista, alvo):
    if lista == []:
        return 0
    elif lista[0] == alvo:
        return 1 + contar_ocorrencias(lista[1:], alvo)
    else:
        return contar_ocorrencias(lista[1:], alvo)
lista = []
while True:
    numero = int(input("Digite um número (0 para parar): "))
    if numero == 0:
        break
    lista.append(numero)
alvo = int(input("Digite o número que deseja procurar: "))
quantidade = contar_ocorrencias(lista, alvo)
print(f"O número {alvo} aparece {quantidade} vez(es)")
"""


"""
S1-Q5) [~10 min] Crie a função remover_vogais(texto) que RETORNA o texto sem as vogais.
Programa principal: leia frases até digitarem "fim" e mostre cada frase sem vogais; no final,mostre quantas frases foram lidas (o "fim" não conta).
Teste: "Banana", "Python e legal", "fim" -> Bnn | Pythn  lgl | Frases lidas: 2
"""
# --- sua solução ---
# Fiz com ajuda da ia poismeu celebro ja cansou
"""
def remover_vogais(texto):
    resultado = ""
    for letra in texto:
        if letra.lower() not in "aeiou":
            resultado += letra
    return resultado
contador = 0
while True:
    frase = input("Digite uma frase (ou 'fim' para encerrar): ")
    if frase.lower() == "fim":
        break
    print(remover_vogais(frase))
    contador += 1
print(f"Frases lidas: {contador}")
"""
        

# ------------------------------------------------------------
#   SIMULADO 2 (sexta): 35 MIN, NO PAPEL, SEM CONSULTAR  (depois de corrigir o Simulado 1)
# ------------------------------------------------------------
#esses fiz no pc por falta de tempo
"""
S2-Q1) [~15 min] Playlist (fila). Menu em while + match: 1 Adicionar música | 2 Tocar próxima |
3 Listar | 4 Sair. Tocar próxima remove a primeira da lista e mostra "Tocando: nome"; se a playlist
estiver vazia, mostre "Playlist vazia". Listar mostra "1 - nome" (use enumerate) e "Total: N".
Opção fora do menu: "Opção inválida".
"""
# --- sua solução ---
"""
playlist = []
while True:
    opcao = int(input(
        "\n1 Adicionar música | 2 Tocar próxima | 3 Listar | 4 Sair\n"
        "Digite a opção desejada: "
    ))
    match opcao:
        case 1:
            musica = input("Digite a música para adicionar à playlist: ")
            playlist.append(musica)
            print("Música adicionada.")
        case 2:
            if playlist == []:
                print("Playlist vazia")
            else:
                musica = playlist.pop(0)
                print("Tocando:", musica)
        case 3:
            if playlist == []:
                print("Playlist vazia")
            else:
                for i, musica in enumerate(playlist, start=1):
                    print(f"{i} - {musica}")
                print("Total:", len(playlist))
        case 4:
            print("Encerrando playlist...")
            break
        case _:
            print("Opção inválida")
"""



"""
S2-Q2) [~10 min] Crie a função separar_pares_impares(lista) que RETORNA duas listas: uma só com os
pares e outra só com os ímpares, na ordem original. Programa principal: leia 5 inteiros numa lista,
chame a função recebendo as duas listas de volta e mostre cada lista com a respectiva soma.
Teste: 1, 2, 3, 4, 5 -> Pares: [2, 4] Soma: 6 | Ímpares: [1, 3, 5] Soma: 9
"""
# --- sua solução ---
"""
def separar_pares_impares(lista):
    pares = []
    impares = []
    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)
    return pares, impares
lista = []
for i in range(5):
    numero = int(input(f"Digite o {i + 1}º número: "))
    lista.append(numero)
pares, impares = separar_pares_impares(lista)
print("Pares:", pares, "| Soma:", sum(pares))
print("Ímpares:", impares, "| Soma:", sum(impares))
"""


"""
S2-Q3) [~10 min] Duas funções RECURSIVAS (sem for/while):
  a) contar_digitos(n): retorna quantos dígitos tem um inteiro positivo. contar_digitos(12345) -> 5
     (dica: n // 10 tira um dígito; caso base: n < 10 -> 1)
  b) maior_da_lista(lista): retorna o maior valor, sem usar max(). maior_da_lista([3, 9, 2, 7]) -> 9
"""
# --- sua solução ---



# ============================================================
#   5. BLOCO EXTRA (reserva; faça na ordem de prioridade do plano)
# ============================================================

"""
X1) [8 min] Leia nomes até o usuário digitar "fim" (em qualquer combinação de maiúsculas e minúsculas).
No final mostre quantos nomes começam com vogal e qual é o maior nome (mais letras). Nenhum nome:
"Nenhum nome informado". Teste: Ana, Bruno, eduardo, FIM -> 2 nomes com vogal | Maior nome: eduardo
Cuidado: nome vazio (só Enter) dá erro em nome[0]. Trate isso.
"""
# --- sua solução ---
"""
li = []
vogais = 0
maior = ""
while True:
    nomes = input("Digite nomes: ")
    if nomes.lower() == "fim":
        break
    if nomes != "":
        li.append(nomes)
        if nomes[0].lower() in "aeiou":
            vogais += 1
        if len(nomes) > len(maior):
            maior = nomes
    else:
        print("Digite um nome válido!")
if li == []:
    print("Nenhum nome informado")
else:
    print("Quantidade de nomes que começam com vogais:", vogais, "Maior nome:", maior)
"""



"""
X2) [8 min] Leia uma frase (sem acentos) e, percorrendo caractere por caractere, conte vogais,
consoantes, dígitos e espaços. Mostre também a frase sem espaços e em maiúsculas.
Teste: "Python 3 e legal" -> Vogais: 4 Consoantes: 8 Dígitos: 1 Espaços: 3
"""
# --- sua solução ---



"""
X3) [10 min] Função estatisticas(lista) que RETORNA menor, maior e média. Programa principal: leia
inteiros até 0 numa lista; lista vazia -> "Nenhum número informado" (e NÃO chame a função).
Teste: 4, 9, 2, 0 -> Menor: 2 Maior: 9 Média: 5.00
"""
# --- sua solução ---



"""
X4) [5 min] (Funções, ex. 11 a 14) area_circulo(raio) com math.pi e raiz_quadrada(n) com math.sqrt
(import math no topo). round(area_circulo(2), 2) -> 12.57 | raiz_quadrada(16) -> 4.0
"""
# --- sua solução ---



"""
X5) [5 min] (Revisão P2, ex. 10) soma_cumulativa(lista): RETORNA nova lista do mesmo tamanho onde cada
posição i guarda a soma dos elementos de 0 até i. [2, 4, 3, 5, 1] -> [2, 6, 9, 14, 15]
"""
# --- sua solução ---



"""
X6) [7 min] (Revisão P2, ex. 9) contar_frequencias(lista): RETORNA DUAS listas: os itens únicos (sem
repetição, na ordem em que aparecem) e quantas vezes cada um apareceu, no mesmo índice.
[3, 6, 7, 8, 6, 8, 9] -> [3, 6, 7, 8, 9] e [1, 2, 1, 2, 1]
"""
# --- sua solução ---



"""
X7) [8 min] (Revisão P2, ex. 8) rotacionar_lista(lista, k): RETORNA a lista deslocada k posições para
a direita (os últimos voltam para o início). [1, 2, 3, 4, 5] com k = 2 -> [4, 5, 1, 2, 3]
Programa principal: leia os números NA MESMA LINHA, separados por espaço (use texto.split() e converta
cada pedaço com int()) e leia o k. Dica: fatiamento lista[a:] + lista[:a]; trate lista vazia e k grande.
"""
# --- sua solução ---



"""
X8) [6 min] (Revisão P2, ex. 7) diferenca_simetrica(l1, l2): RETORNA os elementos que estão em uma das
listas, mas não em ambas. [3, 6, 7, 8] e [3, 6, 7, 9] -> [8, 9]
"""
# --- sua solução ---



"""
X9) [6 min] (Revisão P2, ex. 2) intercalar_listas(l1, l2): RETORNA uma lista com os elementos
intercalados um a um. Programa principal: leia 4 números para cada lista. [1, 2, 3, 4] e [10, 20, 30, 40]
-> [1, 10, 2, 20, 3, 30, 4, 40]
"""
# --- sua solução ---



"""
X10) [10 min] (Revisão P2, ex. 12) busca_binaria(lista, alvo) em lista JÁ ORDENADA, com while: compare com
o elemento do meio e descarte metade. RETORNA o índice ou -1. [1, 3, 5, 7, 9, 11] e alvo 7 -> 3; alvo 4 -> -1
"""
# --- sua solução ---



"""
X11) [10 min] (Revisão P2, ex. 18) mesclar_listas(l1, l2): duas listas JÁ ORDENADAS; RETORNA uma lista
ordenada com todos os elementos, comparando os "cabeçalhos" a cada passo (dois índices i e j; sem sort).
[1, 3, 5, 7] e [2, 4, 6, 8, 9] -> [1, 2, 3, 4, 5, 6, 7, 8, 9]
"""
# --- sua solução ---



"""
X12) [8 min] (Revisão P2, ex. 15) decimal_para_binario(n): RECURSIVA, RETORNA texto com o binário
(divisões sucessivas por 2). Programa principal: while True lendo números; negativo -> mensagem e break.
10 -> "1010" | 5 -> "101" | 0 -> "0".  Dica: n // 2 recursivo + str(n % 2); caso base n < 2.
"""
# --- sua solução ---



"""
X13) [10 min] (Praticando Recursividade, ex. 6, 8, 9) Três funções recursivas:
tamanho_lista(lista) sem len; existe_na_lista(lista, alvo) -> True/False; eh_palindromo_rec(palavra)
comparando primeira e última letra e continuando com o miolo palavra[1:-1].
"""
# --- sua solução ---



"""
X14) [15 min] (Agenda telefônica da aula) Menu: 1 Consultar | 2 Incluir | 3 Alterar | 4 Excluir | 5 Listar | 6 Sair.
  1) pede o nome e diz se existe na lista; 2) inclui o nome e PERGUNTA se quer adicionar outro antes de
  voltar ao menu; 3) pede o nome a alterar, apaga e insere o novo nome NA MESMA POSIÇÃO; 4) exclui só a
  primeira ocorrência; 5) mostra todos; 6) encerra. Use "in" antes de index() e remove().
"""
# --- sua solução ---



"""
X15) [baixa prioridade] (Funções, ex. 10) conta_palavras(texto): RETORNA um dicionário com a contagem de
cada palavra (separadas por espaço). "a b a c b a" -> {'a': 3, 'b': 2, 'c': 1}
Dicionários não aparecem nas aulas nem nas suas anotações; só treine se o professor passou em sala.
"""
# --- sua solução ---



# ============================================================
#   6. AUTOTESTE DE TEORIA (sexta, 5 min): responda de cabeça, depois confira no gabarito
# ============================================================
# T1) O que é bool("False")?
# T2) O que saem range(2, 11, 3), l[1:4] e l[::-1][:2], com l = [10, 20, 30, 40, 50]?
# T3) Quanto valem 7 // 2, 7 % 2, 7 / 2 e 2 ** 3?
# T4) a = [1, 2]; b = a; b.append(3); print(a)  ->  ?   E se fosse b = a.copy()?
# T5) l = [10, 20, 30, 20]; l.remove(20); l.pop(0); print(l)  ->  ?
# T6) True and False or True  ->  ?     not (3 > 2 and 1 > 2)  ->  ?
# T7) for i in range(1, 6): if i == 3: continue; if i == 5: break; print(i)  ->  ?
# T8) def f(x): x * 2   print(f(3))  ->  ? Por quê?
# T9) Qual combinação de métodos faz uma PILHA e qual faz uma FILA?
# T10) Quais são os dois pilares da recursão e o que acontece sem eles?


# ============================================================
#   7. REGISTRO DE ERROS (copie para o papel e preencha a cada correção)
# ============================================================
# Exercício | O que errei | Por quê (qual item da checklist) | Refiz? (S/N)
#
# ============================================================
#   Terminou o Simulado 2? Releia o molde, a checklist e o diagnóstico. Durma cedo e boa prova no sábado.
# ============================================================