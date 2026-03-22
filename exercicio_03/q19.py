def obter_numero():
    n = int(input("Insira um número inteiro: "))
    return n


def calculo(n):
    s = 0
    for i in range(1, n + 1):
        termo = i / (n - i + 1)
        if i % 2 == 0:
            s -= termo
        else:
            s += termo
    return s


def main():
    n = obter_numero()
    print("S =", calculo(n))


main()