def receber_valores():
    valor_inicial = int(input("Insira o A0 -> "))
    while valor_inicial == 0:
        print("Valor inválido para progressão geométrica. Insira outro número diferente de 0.")
        valor_inicial = int(input("Insira o A0 -> "))
    razao = int(input("Insira a razão -> "))
    limite = int(input("Insira o limite -> "))
    return valor_inicial, razao, limite


def main():
    valor_inicial, razao, limite = receber_valores()
    while valor_inicial <= limite:
        print(valor_inicial, end=" ")
        valor_inicial = valor_inicial * razao


main()