def calculo():
    s = 0
    numerador = 1
    for i in range(1, 51):
        s += numerador / i
        numerador += 2
    return s


def main():
    print("S =", calculo())


main()