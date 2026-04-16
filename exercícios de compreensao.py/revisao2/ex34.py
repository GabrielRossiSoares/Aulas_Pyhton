# 34. Escreva um programa que receba um número inteiro maior do que 1, e verifique se o número
# fornecido é primo ou não. 

num = int(input("Digite um número inteiro maior que 1: "))

if num <= 1:
    print("Número inválido para verificação de primo.")
else:
    primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            primo = False
            break
    if primo:
        print(f"O número {num} é primo.")
    else:
        print(f"O número {num} não é primo.")
