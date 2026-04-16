# 26. Escreva um programa que calcule e escreva o valor de S

N = int(input("Digite um número inteiro positivo N: "))

S = 0

for i in range(1, N + 1):
    S += 1 / i

print(f"O valor de S é: {S:.4f}")
