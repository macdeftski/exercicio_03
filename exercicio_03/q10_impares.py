def obter_limites():
    inferior = int(input("Insira o limite inferior: "))
    superior = int(input("Insira o limite superior: "))
    return inferior, superior


def main():
    inferior, superior = obter_limites()
    print(f"Os números ímpares entre {inferior} e {superior} são:", end="")
    for i in range(inferior, superior + 1):
        if i % 2 != 0:
            if i == superior or i == superior - 1:
                print(" e ", end=f"{i}")
                break
            elif i == superior - 2 or i == superior - 3:
                print(" ", end=f"{i}")
            else:
                print(" ", end=f"{i},")
    print(".")


main()