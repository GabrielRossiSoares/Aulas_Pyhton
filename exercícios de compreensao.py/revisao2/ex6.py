# 6. Escreva um programa que peça ao usuário para digitar 10 valores e some-os. 

soma = 0

for i in range(10):
    valor = float(input(f"Digite o {i+1}º valor: "))
    soma += valor

print(f"A soma dos 10 valores é: {soma}")
