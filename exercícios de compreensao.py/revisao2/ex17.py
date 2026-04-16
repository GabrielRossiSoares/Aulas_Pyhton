# 17. Escreva um algoritmo que leia certa quantidade de números e imprima o maior deles. A
# quantidade de números a serem lidos deve será fornecida pelo usuário. 

qtd = int(input("Digite a quantidade de números a serem informados: "))

maior = None

for i in range(qtd):
    valor = float(input(f"Digite o {i+1}º número: "))
    if maior is None or valor > maior:
        maior = valor

print(f"O maior número informado é: {maior}")
