# 33. Escreva um programa que, dado o valor da venda, imprima a comissão que deverá ser paga ao
# vendedor. Para calcular a comissão, considere a tabela abaixo:
# Venda mensal Comissão
# Maior ou igual a R$100.000,00 -> R$700,00 + 16% das vendas
# Menor que R$100.000,00 e maior ou igual a R$80.000,00 -> R$650,00 +14% das vendas
# Menor que R$80.000,00 e maior ou igual a R$60.000,00 -> R$600,00 +14% das vendas
# Menor que R$60.000,00 e maior ou igual a R$40.000,00 -> R$550,00 +14% das vendas
# Menor que R$40.000,00 e maior ou igual a R$20.000,00 -> R$500,00 +14% das vendas
# Menor que R$20.000,00 -> R$400,00 +14% das vendas

def calcular_comissao(venda):
    if venda >= 100000:
        comissao = 700 + 0.16 * venda
    elif venda >= 80000:
        comissao = 650 + 0.14 * venda
    elif venda >= 60000:
        comissao = 600 + 0.14 * venda
    elif venda >= 40000:
        comissao = 550 + 0.14 * venda
    elif venda >= 20000:
        comissao = 500 + 0.14 * venda
    else:  # menor que 20000
        comissao = 400 + 0.14 * venda

    return f"Comissão: R$ {comissao:.2f}"


print(calcular_comissao(120000))
print(calcular_comissao(85000)) 
print(calcular_comissao(35000)) 
print(calcular_comissao(15000)) 
