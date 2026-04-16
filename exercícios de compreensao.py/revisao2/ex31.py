# 31. Faça um Programa que leia 20 números inteiros e armazene-os em uma LISTA. Armazene os
# números pares na lista PAR e os números IMPARES na lista ímpar. Imprima os três vetores. 

numeros = []
pares = []
impares = []

for i in range(20):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print(f"Números digitados: {numeros}")
print(f"Números pares: {pares}")
print(f"Números ímpares: {impares}")
