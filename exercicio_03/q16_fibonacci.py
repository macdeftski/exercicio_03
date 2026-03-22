def obter_numero():
    n = int(input("Insira um número inteiro maior ou igual a 2: "))
    while n < 2:
        print("O número precisa ser maior ou igual a 2.")
        n = int(input("Insira um número inteiro maior ou igual a 2: "))
    return n


def main():
    n = obter_numero()
    s = 1
    s1 = 0
    s2 = 0
    for i in range(n):
        print(s, end=" ")
        s2 = s
        s = s + s1
        s1 = s2


main()