# Crie uma mini calculadora mostre ao usuário um menu com 4 opções de operações matemáticas
# (as básicas, por exemplo). O usuário escolhe uma das opções e o seu programa então pede dois
# valores numéricos e realiza a operação, mostrando o resultado e finalizando o programa


print("Digite a operação desejada:")
print("1 - Subtrair")
print("2 - Somar")
print("3 - Multiplicar")
print("4 - Dividir")

mat = int(input("O que deseja fazer?"))

x = float(input("Digite o primeiro número:"))
y = float(input("Digite o segundo número:"))


def calc(x, y):

    if mat == 1:
        res = x - y
        return res

    elif mat == 2:
        res = x + y
        return res

    elif mat == 3:
        res = x * y
        return res

    else:
        mat == 4
        res = x / y
        return res
print(calc(x,y))
print(":.2f".format(calc(x,y)))
