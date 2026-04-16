# 38. Faça um programa que leia um conjunto não determinado de valores, um de cada vez, e escreva
# para cada um dos valores lidos, o quadrado, o cubo e a raiz quadrada. Finalize a entrada de dados
# com um valor negativo ou zero. 

import math

while True:
    num = float(input("Digite um número (zero ou negativo para encerrar): "))
    if num <= 0:
        print("Encerrando o programa.")
        break
    quadrado = num ** 2
    cubo = num ** 3
    raiz = math.sqrt(num)
    print(f"Número: {num}")
    print(f"Quadrado: {quadrado}")
    print(f"Cubo: {cubo}")
    print(f"Raiz quadrada: {raiz:.2f}\n")
