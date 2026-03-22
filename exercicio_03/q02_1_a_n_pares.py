def receber_n():
    n = int(input("Insira um número inteiro (n): "))
    return n


def main():
    n = receber_n()
    for i in range(n):
        if i % 2 != 0:
            print(i + 1, end=" ")


main()