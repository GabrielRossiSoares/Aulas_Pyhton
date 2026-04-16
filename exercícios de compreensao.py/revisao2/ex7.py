# 7. Escreva um programa que leia 10 inteiros e imprima sua média. 

soma = 0

for i in range(10):
    valor = int(input(f"Digite o {i+1}º inteiro: "))
    soma += valor

media = soma / 10
print(f"A média dos 10 inteiros é: {media}")
