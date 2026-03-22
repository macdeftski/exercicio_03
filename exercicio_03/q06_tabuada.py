def obter_numero():
    n = int(input("Insira um número inteiro: "))
    return n


def selecionar_operacao():
    print("""
    1 - Adição
    2 - Subtração
    3 - Multiplicação
    4 - Divisão
    """)
    operador = int(input("Digite o código do operador desejado: "))
    return operador


def adicao(n):
    for i in range(1, 11):
        print(f"{n} + {i} = {n + i}")


def subtracao(n):
    for i in range(1, 11):
        print(f"{n + 1 * i} - {n} = {(n + 1 * i) - n}")


def multiplicacao(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")


def divisao(n):
    for i in range(1, 11):
        print(f"{i * n} / {n} = {(i * n) // n}")


def main():
    n = obter_numero()
    operador = selecionar_operacao()
    if operador == 1:
        adicao(n)
    elif operador == 2:
        subtracao(n)
    elif operador == 3:
        multiplicacao(n)
    elif operador == 4:
        divisao(n)
    else:
        print("Operador inválido.")
        

main()