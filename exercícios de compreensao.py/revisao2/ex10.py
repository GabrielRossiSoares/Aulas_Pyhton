# 10. Crie um programa que leia um número inteiro N e depois imprima os N primeiros números
# naturais ímpares. 

N = int(input("Digite o valor de N: "))

contador = 0
for i in range(1, N*2, 2): 
    print(i)
    contador += 1
    if contador == N:
        break
