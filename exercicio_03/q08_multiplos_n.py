def obter_numeros():
    n = int(input("Insira um número inteiro: "))
    inferior = int(input("Insira o limite inferior: "))
    superior = int(input("Insira o limite superior: "))
    return n, inferior, superior


def main():
    n, inferior, superior = obter_numeros()
    print(f"Os múltiplos de {n} entre {inferior} e {superior} são:", end=" ")
    for i in range(inferior, superior + 1):
        if i % n == 0:
            print(i, end=" ")
    

main()