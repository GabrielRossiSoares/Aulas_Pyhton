# 28. Um funcionário recebe aumento anual. Em 2019 foi contratado por 4000 reais. Em 2020 recebeu
# aumento de 1.5%. A partir de 2021, os aumentos sempre correspondem ao dobro do ano
# anterior. Faça um programa que determine o salário atual do funcionário.

salario = 4000.0 
ano = 2019

salario += salario * 0.015
ano += 1

aumento_percentual = 0.015 * 2
while ano < 2025: 
    salario += salario * aumento_percentual
    aumento_percentual *= 2
    ano += 1

print(f"O salário atual em {ano} é: R${salario:.2f}")
