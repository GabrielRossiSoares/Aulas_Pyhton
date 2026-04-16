# 31. Escrever um programa que leia o código do produto escolhido do cardápio de uma lanchonete
# e a quantidade. O programa deve calcular o valor a ser pago por aquele lanche. Considere que a
# cada execução somente será calculado um pedido. O cardápio da lanchonete segue o padrão
# abaixo:
# Especificação Código Preço
# Hot Dog -> 100 -> 1.20
# Bauru -> 101 -> 1.30
# X-Salada -> 102 -> 1.50
# X-BACON -> 103 -> 1.20
# X-Burguer -> 104 -> 17.00
# Suco de Laranja -> 105 -> 9.50
# Refrigerante -> 106 -> 6.00 

def calcular_pedido(codigo, quantidade):
    if codigo == 100:
        preco = 1.20
    elif codigo == 101:
        preco = 1.30
    elif codigo == 102:
        preco = 1.50
    elif codigo == 103:
        preco = 1.20
    elif codigo == 104:
        preco = 17.00
    elif codigo == 105:
        preco = 9.50
    elif codigo == 106:
        preco = 6.00
    else:
        return "Código inválido"

    total = preco * quantidade
    return f"Total a pagar: R$ {total:.2f}"


print(calcular_pedido(100, 2))  
print(calcular_pedido(104, 1))  
print(calcular_pedido(105, 3))  
print(calcular_pedido(999, 1))  