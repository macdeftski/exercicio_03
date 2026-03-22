def obter_numero():
    n = int(input("Insira um número inteiro: "))
    return n


def main():
    n = obter_numero()
    s = 1
    for i in range(2, n + 2):
        print(s, end=" ")
        s = s + i


main()