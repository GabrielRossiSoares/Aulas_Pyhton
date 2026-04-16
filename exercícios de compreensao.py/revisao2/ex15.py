# 15. Escreva um programa que leia um número inteiro positivo ímpar N e imprima todos os números
# ímpares de 1 até N em ordem crescente. 

N = int(input("Digite um número inteiro positivo ímpar N: "))

for i in range(1, N + 1, 2): 
    print(i)
