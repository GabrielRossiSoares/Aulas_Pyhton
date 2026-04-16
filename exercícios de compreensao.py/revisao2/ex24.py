# 24. Crie um programa que leia um número indeterminado de idades de indivíduos (pare quando for
# informada a idade 0), e calcule a idade média desse grupo. 

max_entradas = 100 
soma = 0
contador = 0

for i in range(max_entradas):
    idade = int(input(f"Digite a {i+1}ª idade (0 para encerrar): "))
    if idade == 0:
        break
    soma += idade
    contador += 1

if contador > 0:
    media = soma / contador
    print(f"A idade média do grupo é: {media:.2f}")
else:
    print("Nenhuma idade foi informada.")
