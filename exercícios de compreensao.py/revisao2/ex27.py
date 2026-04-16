# 27. Elabore um programa que faça leitura de vários números inteiros, até que se digite um número
# negativo. O programa tem que retornar o maior e o menor número lido. 

max_entradas = 100 
maior = None
menor = None

for i in range(max_entradas):
    valor = float(input(f"Digite o {i+1}º número (negativo para encerrar): "))
    if valor < 0:
        break
    if maior is None or valor > maior:
        maior = valor
    if menor is None or valor < menor:
        menor = valor

if maior is not None:
    print(f"O maior número digitado foi: {maior}")
    print(f"O menor número digitado foi: {menor}")
else:
    print("Nenhum número válido foi informado.")
