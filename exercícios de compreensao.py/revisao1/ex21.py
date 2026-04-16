# Escreva um programa que leia um inteiro entre 1 e 12 e imprima o mês correspondente a este
# número. Isto e, janeiro se é 1, fevereiro é 2, e assim por diante. 

meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

mes = int(input("Digite o mês que deseja de 1 à 12: "))

if 1 <= mes <= 12:
    print(meses[mes-1])
else:
    print("Número inválido! Digite de 1 a 12.")