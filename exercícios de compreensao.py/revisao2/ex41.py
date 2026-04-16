# 41. Faça um programa que calcule a diferença entre a soma dos quadrados dos primeiros 100
# números naturais e o quadrado da soma. Ex: A soma dos quadrados dos dez primeiros números
# naturais e,
# 12 + 22 + ... + 102 = 385
# • quadrado da soma dos dez primeiros números naturais é,
# (1 + 2 + ... + 10)2 = 552 = 3025
# A diferença entre a soma dos quadrados dos dez primeiros números naturais e o quadrado da
# soma e 3025-385 = 2640.

n = 100
soma = 0
soma_dos_quadrados = 0

for i in range(1, n + 1):
    soma += i
    soma_dos_quadrados += i ** 2

quadrado_da_soma = soma ** 2
diferenca = quadrado_da_soma - soma_dos_quadrados

print(f"Soma dos quadrados: {soma_dos_quadrados}")
print(f"Quadrado da soma: {quadrado_da_soma}")
print(f"Diferença: {diferenca}")
