# 38. Calcule as raízes da equação de 2o grau.
# Lembrando que:
# Onde
# ∆ = B2−4ac
# E ax2+ bx + c = 0 representa uma equação de 2o grau.
# A variável a tem que ser diferente de zero. Caso seja igual, imprima a mensagem “Não é equação
# de segundo grau”.
# i. Se ∆ < 0, não existe real. Imprima a mensagem: Não existe raiz.
# ii. Se ∆ = 0, existe uma raiz real. Imprima a raiz e a mensagem: Raiz única. iii.
# Se ∆ ≥ 0, imprima as duas raízes reais.

import math

def calcular_raizes(a, b, c):
    if a == 0:
        return "Não é equação de segundo grau"

    delta = b**2 - 4*a*c

    if delta < 0:
        return "Não existe raiz"
    elif delta == 0:
        x = -b / (2*a)
        return f"Raiz única: x = {x:.2f}"
    else: 
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        return f"Duas raízes reais: x1 = {x1:.2f}, x2 = {x2:.2f}"


print(calcular_raizes(1, -3, 2))  
print(calcular_raizes(1, 2, 1))  
print(calcular_raizes(1, 0, 1))  
print(calcular_raizes(0, 2, 1))   