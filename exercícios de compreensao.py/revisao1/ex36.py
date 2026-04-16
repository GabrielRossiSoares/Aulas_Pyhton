# 36. Crie um algoritmo que calcule o IMC de uma pessoa e mostre sua classificação de acordo com a
# tabela abaixo:
# IMC Classificação
# < 18,5 Abaixo do Peso
# 18,6 - 24,9 -> Saudável
# 25,0 - 29,9 -> Peso em excesso
# 30,0 - 34,9 -> Obesidade Grau I
# 35,0 - 39,9 -> Obesidade Grau II (severa)
# ≥ 40,0 -> Obesidade Grau III (mórbida) 

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)

    if imc < 18.5:
        classificacao = "Abaixo do Peso"
    elif 18.5 <= imc <= 24.9:
        classificacao = "Saudável"
    elif 25.0 <= imc <= 29.9:
        classificacao = "Peso em excesso"
    elif 30.0 <= imc <= 34.9:
        classificacao = "Obesidade Grau I"
    elif 35.0 <= imc <= 39.9:
        classificacao = "Obesidade Grau II (severa)"
    else: 
        classificacao = "Obesidade Grau III (mórbida)"

    return f"IMC: {imc:.1f} → {classificacao}"


print(calcular_imc(50, 1.70))   
print(calcular_imc(65, 1.70))  
print(calcular_imc(80, 1.70))  
print(calcular_imc(95, 1.70))   
print(calcular_imc(110, 1.70))  
print(calcular_imc(120, 1.70))  
