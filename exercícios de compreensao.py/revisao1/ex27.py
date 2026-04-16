# 27. Determine se um determinado ano lido é bissexto. Sendo que um ano e bissexto se for divisível
# por 400 ou se for divisível por 4 e não for divisível por 100. Por exemplo: 1988, 1992, 1996 

def verificar_bissexto(ano):
    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        return "Ano bissexto"
    else:
        return "Ano comum"


print(verificar_bissexto(1988))
print(verificar_bissexto(1992))
print(verificar_bissexto(1996))
print(verificar_bissexto(1900))
print(verificar_bissexto(2000))
