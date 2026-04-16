# 19. Ler uma sequência de números inteiros e determinar se eles são pares ou não. Deverá ser
# informado o número de dados lidos e número de valores pares. O processo termina quando for
# digitado o número 0. 

n = int(input("Digite a quantidade de números que deseja informar: "))

pares = 0

for i in range(n):
    valor = int(input(f"Digite o {i+1}º número (0 para encerrar): "))
    if valor == 0:
        break
    if valor % 2 == 0:
        pares += 1

print(f"Número de valores pares informados: {pares}")
