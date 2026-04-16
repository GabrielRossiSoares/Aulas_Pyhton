# 37. Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas
# no mês. Calcule e mostre o total do seu salário no referido mês, sabendo-se que são descontados
# 11% para o Imposto de Renda, 8% para o INSS e 5% para o sindicato, faça um programa que nos
# dê:
# - salário bruto.
# - quanto pagou ao INSS.
# - quanto pagou ao sindicato.
# - o salário líquido. calcule os descontos e o salário líquido, conforme a tabela abaixo:
# IR (11%) INSS (8%) Sindicato (5 %)
# - Salário Bruto : R$
# - Salário Líquido: R$
# Obs.: Salário Bruto - Descontos = Salário Líquido.

def calcular_salario(hora, horas_trabalhadas):
    salario_bruto = hora * horas_trabalhadas

    ir = 0.11 * salario_bruto
    inss = 0.08 * salario_bruto
    sindicato = 0.05 * salario_bruto

    salario_liquido = salario_bruto - (ir + inss + sindicato)

    return f"""
Salário Bruto: R$ {salario_bruto:.2f}
Desconto IR (11%): R$ {ir:.2f}
Desconto INSS (8%): R$ {inss:.2f}
Desconto Sindicato (5%): R$ {sindicato:.2f}
Salário Líquido: R$ {salario_liquido:.2f}
"""


print(calcular_salario(50, 160))
