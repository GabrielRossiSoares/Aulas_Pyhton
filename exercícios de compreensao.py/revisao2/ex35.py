# 35. Escreva um programa que leia um inteiro não negativo n e imprima a soma dos n primeiros
# números primos. 

n = int(input("Digite quantos números primos deseja somar: "))
contador = 0
numero = 2
soma = 0

while contador < n:
    primo = True
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            primo = False
            break
    if primo:
        soma += numero
        contador += 1
    numero += 1

print(f"A soma dos {n} primeiros números primos é: {soma}")
