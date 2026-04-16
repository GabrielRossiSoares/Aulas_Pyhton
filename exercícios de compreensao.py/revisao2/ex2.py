# 2. Crie um programa que determine o mostre os 5 primeiros números ímpares, considerando
# números maiores que 0. 

contador = 0
for i in range(1, 20, 2): 
    print(i)
    contador += 1
    if contador == 5:
        break
