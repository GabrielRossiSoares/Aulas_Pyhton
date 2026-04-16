def retorna_padrao(num, valor):
    lista = []
    for i in range(num):
        lista.append(valor)
    return lista


nova_lista = retorna_padrao(8, "oi")
print(nova_lista)
