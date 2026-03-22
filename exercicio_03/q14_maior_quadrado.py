def obter_numero():
    n = int(input("Insira um número inteiro: "))
    return n


def main():
    n = obter_numero()
    maior_quadrado = 0
    for i in range(n):
        if i ** 2 < n:
            maior_quadrado = i ** 2
        else:
            break
    print(f"O maior quadrado antes de {n} é {maior_quadrado}.")


main()