# 8. Escreva um programa que leia 10 inteiros positivos, ignorando não positivos, e imprima sua
# média. 

soma = 0
cont = 0

for i in range(10):
    valor = int(input(f"Digite o {i+1}º inteiro positivo: "))
    if valor > 0:
        soma += valor
        cont += 1
    else:
        print("Número não positivo, será ignorado.")

if cont > 0:
    media = soma / cont
    print(f"A média dos {cont} números positivos é: {media}")
else:
    print("Nenhum número positivo foi digitado.")
