# 30. Escreva um algoritmo que leia um vetor com 10 posições de números intei

vetor = []

for i in range(10):
    num = int(input(f"Digite o {i+1}º número: "))
    vetor.append(num)

valor = int(input("Digite o valor a ser verificado: "))

if valor in vetor:
    print(f"O valor {valor} está presente no vetor.")
else:
    print(f"O valor {valor} não está presente no vetor.")
