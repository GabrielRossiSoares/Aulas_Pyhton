# 18. Escreva um algoritmo que leia um número inteiro entre 100 e 9999 e imprima na saída cada um
# dos algarismos que compõem o número. 

num = int(input("Digite um número inteiro entre 100 e 9999: "))

if 100 <= num <= 9999:
    print("Os algarismos do número são:")
    for digito in str(num):
        print(digito)
else:
    print("Número fora do intervalo permitido.")
