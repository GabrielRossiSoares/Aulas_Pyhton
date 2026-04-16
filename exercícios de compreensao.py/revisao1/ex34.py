# 34. Uma empresa decide dar um aumento aos seus funcionários de acordo com uma tabela´ que
# considera o salário atual e o tempo de serviço de cada funcionário. Os funcionários com menor
# salário terão um aumento proporcionalmente maior do que os funcionários com um salário maior, e conforme o tempo de serviço na empresa, cada funcionário irá receber um bônus
# adicional de salário. Crie um programa que leia:
# • o valor do salário atual do funcionário;
# • o tempo de serviço desse funcionário na empresa (número de anos de trabalho na
# empresa).
# Use as tabelas abaixo para calcular o salário reajustado deste funcionário e imprima o valor do
# salário final reajustado, ou uma mensagem caso o funcionário não tenha direito a nenhum
# aumento.
# Salário Atual Reajuste (%) Tempo de Serviço Bônus
# Até 500,00 -> 25% -> Abaixo de 1 ano -> Sem bônus
# Até 1000,00 -> 20% -> De 1 a 3 anos -> 100,00
# Até 1500,00 -> 15% -> De 4 a 6 anos -> 200,00
# Até 2000,00 -> 10% -> De 7 a 10 anos -> 300,00
# Acima de 2000,00 -> Sem reajuste -> Mais de 10 anos -> 500,00

def calcular_salario_final(salario, tempo_servico):
    # Primeiro: aplicar reajuste de acordo com o salário
    if salario <= 500:
        reajuste = 0.25
    elif salario <= 1000:
        reajuste = 0.20
    elif salario <= 1500:
        reajuste = 0.15
    elif salario <= 2000:
        reajuste = 0.10
    else: 
        reajuste = 0.0

    salario_reajustado = salario + (salario * reajuste)

    if tempo_servico < 1:
        bonus = 0
    elif 1 <= tempo_servico <= 3:
        bonus = 100
    elif 4 <= tempo_servico <= 6:
        bonus = 200
    elif 7 <= tempo_servico <= 10:
        bonus = 300
    else: 
        bonus = 500

    salario_final = salario_reajustado + bonus

    if reajuste == 0 and bonus == 0:
        return "O funcionário não tem direito a aumento"
    else:
        return f"Salário final reajustado: R$ {salario_final:.2f}"


print(calcular_salario_final(400, 0.5))  
print(calcular_salario_final(800, 2))  
print(calcular_salario_final(1200, 5)) 
print(calcular_salario_final(1800, 8)) 
print(calcular_salario_final(2500, 12))  
print(calcular_salario_final(2500, 0.5)) 
