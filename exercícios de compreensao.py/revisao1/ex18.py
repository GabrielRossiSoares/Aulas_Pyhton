# Escreva um programa que leia um número inteiro maior do que zero e devolva, na tela, a soma
# de todos os seus algarismos. Por exemplo, ao número 251 corresponderá o valor 8 (2 + 5 + 1).
# Se o número lido não for maior do que zero, o programa termina com a mensagem “Número
# inválido”.

numero = int(input("Digite um numero que deseja calcular:"))

if numero <= 0:
    print("Número inválido")
else:
    soma = 0
    n = numero

    while n > 0:
        soma += n % 10
        n = n // 10

    print("A soma dos algarismos é:", soma)
