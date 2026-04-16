# 9. Escreva um programa que leia 10 números e escreva o menor valor lido e o maior valor lido. 

menor = None
maior = None

for i in range(10):
    valor = float(input(f"Digite o {i+1}º número: "))
    
    if menor is None or valor < menor:
        menor = valor
    if maior is None or valor > maior:
        maior = valor

print(f"Menor valor digitado: {menor}")
print(f"Maior valor digitado: {maior}")
