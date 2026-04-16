# Crie um programa que receba a altura e o sexo de uma pessoa e calcule e mostre seu peso ideal,
# utilizando as seguintes formulas (onde h corresponde à altura):
# • Homens: (72.7∗ h)−58
# • Mulheres: (62,1∗ h)−44,7



altura = float(input("Qual a sua altura:"))
sexo =input("Digite seu sexo ('masculino' ou 'feminino'):")

if sexo == 'feminino':
    feminino = ( 62.1 * altura ) -44.7
    print("Seu peso ideal é de :",feminino)
    
else: 
    masculino = ( 72.7 * altura ) -58
    print ("Seu peso ideal é de:",masculino)