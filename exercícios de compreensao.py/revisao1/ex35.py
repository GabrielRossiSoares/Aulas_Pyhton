# 35. O custo ao consumidor de um carro novo e a soma do custo de fábrica, da comissão do
# distribuidor, e dos impostos. A comissão e os impostos são calculados sobre o custo de fábrica,
# de acordo com a tabela abaixo. Leia o custo de fábrica e escreva o custo ao consumidor.
# CUSTO DE FÁBRICA % DO DISTRIBUIDOR % DOS IMPOSTOS
# até R$12.000,00 -> 5 -> isento
# entre R$12.000,00 e 25.000,00 -> 10 -> 15
# acima de R$25.000,00 -> 15 -> 20 

def custo_consumidor(custo_fabrica):
    if custo_fabrica <= 12000:
        comissao = 0.05 * custo_fabrica
        impostos = 0
    elif custo_fabrica <= 25000:
        comissao = 0.10 * custo_fabrica
        impostos = 0.15 * custo_fabrica
    else: 
        comissao = 0.15 * custo_fabrica
        impostos = 0.20 * custo_fabrica

    custo_final = custo_fabrica + comissao + impostos
    return f"Custo ao consumidor: R$ {custo_final:.2f}"


print(custo_consumidor(10000))  
print(custo_consumidor(20000)) 
print(custo_consumidor(30000)) 