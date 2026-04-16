# 25. Elabore um algoritmo para fazer cálculo de potenciação. Ou seja, x^y. (Exemplo: 3^4 = 3 x 3 x 3
# x 3). Seu algoritmo deverá solicitar que o usuário entre com o valor da base (x) e do expoente (y)
# e apresentar o resultado do cálculo sem utilizar os operadores (por exemplo **). Para resolver o
# problema utilize estrutura de repetição. 

x = float(input("Digite a base (x): "))
y = int(input("Digite o expoente (y, inteiro não negativo): "))

resultado = 1
for i in range(y):
    resultado *= x

print(f"{x}^{y} = {resultado}")
