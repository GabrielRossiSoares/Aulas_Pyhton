# 20. Crie um programa que receba dois números. Calcule e mostre:
# • a soma dos números pares desse intervalo de números, incluindo os números digitados;
# • a multiplicação dos números ímpares desse intervalo, incluindo os digitados; 

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

inicio = min(num1, num2)
fim = max(num1, num2)

soma_pares = 0
multiplicacao_impares = 1
tem_impar = False 

for i in range(inicio, fim + 1):
    if i % 2 == 0:
        soma_pares += i
    else:
        multiplicacao_impares *= i
        tem_impar = True

print(f"Soma dos números pares no intervalo: {soma_pares}")
if tem_impar:
    print(f"Multiplicação dos números ímpares no intervalo: {multiplicacao_impares}")
else:
    print("Não há números ímpares no intervalo.")
