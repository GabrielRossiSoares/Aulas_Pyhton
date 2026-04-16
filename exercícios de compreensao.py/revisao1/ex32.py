# 32. Um produto vai sofrer aumento de acordo com a tabela abaixo. Leia o preço antigo, calcule e
# escreva o preço novo, e escreva uma mensagem em função do preço novo (de acordo com a
# segunda tabela).
# PREÇO ANTIGO PERCENTUAL DE AUMENTO
# até R$ 50 -> 5%
# entre R$ 50 e R$ 100 -> 10%
# acima de R$ 100 -> 15% 

def reajuste_preco(preco_antigo):
    if preco_antigo <= 50:
        aumento = 0.05
    elif preco_antigo <= 100:
        aumento = 0.10
    else:
        aumento = 0.15

    preco_novo = preco_antigo + (preco_antigo * aumento)
    return f"Preço antigo: R$ {preco_antigo:.2f} → Preço novo: R$ {preco_novo:.2f}"


print(reajuste_preco(40)) 
print(reajuste_preco(75)) 
print(reajuste_preco(150))