def obter_numero():
    n = int(input("Insira o número de habitantes: "))
    return n


def obter_informacoes(n):
    habitantes = []
    for i in range(n):
        salario = float(input(f"Insira o salário do habitante {i + 1}: "))
        filhos = int(input(f"Insira o número de filhos do habitante {i + 1}: "))
        habitantes.append((salario, filhos))
    return habitantes


def calcular_media_salarios(habitantes):
    soma_salarios = 0
    for i in range(len(habitantes)):
        soma_salarios += habitantes[i][0]
    media_salarios = soma_salarios / len(habitantes)
    return media_salarios


def calcular_media_filhos(habitantes):
    soma_filhos = 0
    for i in range(len(habitantes)):
        soma_filhos += habitantes[i][1]
    media_filhos = soma_filhos / len(habitantes)
    return media_filhos


def calculo_salario(habitantes):
    salario_ate_1000 = 0
    for i in range(len(habitantes)):
        if habitantes[i][0] <= 1000:
            salario_ate_1000 += 1
    percentual_salario_ate_1000 = (salario_ate_1000 / len(habitantes)) * 100
    return percentual_salario_ate_1000


def main():
    n = obter_numero()
    habitantes = obter_informacoes(n)
    media_salarios = calcular_media_salarios(habitantes)
    media_filhos = calcular_media_filhos(habitantes)
    percentual_salario_ate_1000 = calculo_salario(habitantes)
    print(f"A média dos salários é {media_salarios:.2f}.")
    print(f"A média do número de filhos é {media_filhos:.2f}.")
    print(f"O percentual de habitantes com salário até R$ 1000,00 é {percentual_salario_ate_1000:.2f}%.")


main()