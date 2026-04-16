# 30. Escreva um programa que, dada a idade de um nadador, classifique-o em uma das seguintes
# categorias:
# Categoria Idade
# Infantil A -> 5 a 7
# Infantil B -> 8 a 10
# Juvenil A -> 11 a 13
# Juvenil B -> 14 a 17
# Sênior -> maiores de 18 anos 

def classificar_nadador(idade):
    if 5 <= idade <= 7:
        return "Infantil A"
    elif 8 <= idade <= 10:
        return "Infantil B"
    elif 11 <= idade <= 13:
        return "Juvenil A"
    elif 14 <= idade <= 17:
        return "Juvenil B"
    elif idade >= 18:
        return "Sênior"
    else:
        return "Sem categoria (idade abaixo de 5 anos)"


print(classificar_nadador(6))  
print(classificar_nadador(9))  
print(classificar_nadador(12)) 
print(classificar_nadador(16)) 
print(classificar_nadador(20)) 
print(classificar_nadador(3))  