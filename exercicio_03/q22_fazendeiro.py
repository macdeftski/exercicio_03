def obter_numero():
    n = int(input("Insira o número de bois: "))
    return n


def obter_informacoes():
    n_identificacao = int(input("Insira o número de identificação do boi: "))
    nome = input("Insira o nome do boi: ")
    peso = float(input("Insira o peso do boi: "))
    return n_identificacao, nome, peso


def mais_magro(n, peso):
    mais_magro = peso[0]
    for i in range(n):
        if peso[i] < mais_magro:
            mais_magro = peso[i]
    return mais_magro


def mais_gordo(n, peso):
    mais_gordo = peso[0]
    for i in range(n):
        if peso[i] > mais_gordo:
            mais_gordo = peso[i]
    return mais_gordo


def main():
    n = obter_numero()
    n_identificacao = []
    nome = []
    peso = []
    for i in range(n):
        n_id, n_nome, n_peso = obter_informacoes()
        n_identificacao.append(n_id)
        nome.append(n_nome)
        peso.append(n_peso)
    print(f"O boi mais magro é {nome[peso.index(mais_magro(n, peso))]} com o peso de {mais_magro(n, peso)} kg.")
    print(f"O boi mais gordo é {nome[peso.index(mais_gordo(n, peso))]} com o peso de {mais_gordo(n, peso)} kg.")


main()