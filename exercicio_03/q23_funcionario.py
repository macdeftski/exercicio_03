def obter_informacoes():
    codigo = int(input("Insira o código do funcionário: "))
    horas_trabalhadas = int(input("Insira o número de horas trabalhadas: "))
    n_dependentes = int(input("Insira o número de dependentes: "))
    return codigo, horas_trabalhadas, n_dependentes


def calcular_salario(horas_trabalhadas, n_dependentes):
    salario = (horas_trabalhadas * 10) + (n_dependentes * 50)
    return salario


def calcular_imposto(salario):
    inss = salario * 0.085
    ir = salario * 0.05
    return inss, ir


def main():
    codigo, horas_trabalhadas, n_dependentes = obter_informacoes()
    salario = calcular_salario(horas_trabalhadas, n_dependentes)
    inss, ir = calcular_imposto(salario)
    salario_liquido = salario - inss - ir
    print(f"O salário líquido do funcionário {codigo} é R$ {salario_liquido:.2f}.")


main()