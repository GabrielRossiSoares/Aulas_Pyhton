# 39. Faça um programa que gera um número aleatório de 1 a 100. O usuário deve tentar acertar qual
# o número foi gerado, a cada tentativa o programa deverá informar se o chute e menor ou maior
# que o número gerado. O programa acaba quando o usuário acerta o número gerado. O programa
# deve informar em quantas tentativas o número foi descoberto. 

import random

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    chute = int(input("Tente adivinhar o número (1 a 100): "))
    tentativas += 1
    if chute < numero_secreto:
        print("Chute menor que o número secreto.")
    elif chute > numero_secreto:
        print("Chute maior que o número secreto.")
    else:
        print(f"Parabéns! Você acertou o número em {tentativas} tentativas.")
        break
