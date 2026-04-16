# 28. Uma empresa vende o mesmo produto para quatro diferentes estados. Cada estado possui uma
# taxa diferente de imposto sobre o produto (MG 7%; SP 12%; RJ 15%; MS 8%). Crie um programa
# em que o usuário entre com o valor e o estado destino do produto e o programa retorne o preço
# final do produto acrescido do imposto do estado em que ele será vendido. Se o estado digitado
# não for válido, mostrar uma mensagem de erro. 

def preco_final(valor, estado):
    if estado == "MG":
        imposto = 0.07
    elif estado == "SP":
        imposto = 0.12
    elif estado == "RJ":
        imposto = 0.15
    elif estado == "MS":
        imposto = 0.08
    else:
        return "Erro: estado inválido"

    total = valor + (valor * imposto)
    return f"Preço final em {estado}: R$ {total:.2f}"


print(preco_final(100, "MG")) 
print(preco_final(100, "SP")) 
print(preco_final(100, "RJ")) 
print(preco_final(100, "MS")) 