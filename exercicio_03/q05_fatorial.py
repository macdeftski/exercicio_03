def obter_numero():
    n = int(input("Insira um número inteiro: "))
    return n


def calcular_fatorial(numeros):
    fatorial = 1
    for i in range(len(numeros)):
        fatorial = fatorial * numeros[i]
    return fatorial


def main():
    numeros = []
    n = obter_numero()
    while n > 0:
        numeros.append(n)
        n = n - 1
    fatorial = calcular_fatorial(numeros)
    print(fatorial)


main()