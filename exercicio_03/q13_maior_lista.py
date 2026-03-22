def obter_lista():
    n = int(input("Insira o tamanho da lista: "))
    lista = []
    for i in range(n):
        lista.append(int(input(f"Insira o {i + 1}o item da lista: ")))
    return n, lista


def main():
    n, lista = obter_lista()
    maior = 0
    for i in range(n):
        if lista[i] > maior:
            maior = lista[i]
    print(f"O maior elemento da lista é {maior}.")


main()