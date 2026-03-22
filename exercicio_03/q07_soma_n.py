def obter_numero():
    n = int(input("Insira um número: "))
    return n


def main():
    n = obter_numero()
    soma = 0
    for i in range(n):
        soma += i + 1
    print(f"A soma de todos os números inteiros de 1 a N é", soma)


main()