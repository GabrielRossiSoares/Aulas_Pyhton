# 3. Crie um programa que determine o mostre os 10 primeiros números pares, considerando
# números maiores que 0. 

contador = 0
for i in range(2, 50, 2): 
    print(i)
    contador += 1
    if contador == 10:
        break
