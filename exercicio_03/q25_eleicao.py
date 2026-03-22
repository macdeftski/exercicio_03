def obter_numero():
    n = int(input("Insira o número de eleitores: "))
    return n


def obter_codigo():
    print("""
    1 = Beijoca da Bahia
    2 = Zé do Picolé
    3 = Mago Véi
    9 = Voto Nulo
    0 = Voto em Branco
    """)
    codigo = int(input("Insira o código do candidato: "))
    return codigo


def main():
    n = obter_numero()
    beijoca = 0
    ze = 0
    mago = 0
    nulos = 0
    brancos = 0
    for i in range(n):
        codigo = obter_codigo()
        if codigo == 1:
            beijoca += 1
        elif codigo == 2:
            ze += 1
        elif codigo == 3:
            mago += 1
        elif codigo == 9:
            nulos += 1
        elif codigo == 0:
            brancos += 1
        else:
            print("Código inválido. Voto não contabilizado.")
    print(f"""Resultados da Eleição:
    Beijoca da Bahia: {beijoca} votos
    Zé do Picolé: {ze} votos
    Mago Véi: {mago} votos
    Votos Nulos: {nulos}
    Votos em Branco: {brancos}""")
    print(f"Vencedor: ", end="")
    if beijoca > ze and beijoca > mago:
        print("Beijoca da Bahia")
    elif ze > mago:
        print("Zé do Picolé")
    else:
        print("Mago Véi")


main()