# 42. Em uma eleição presidencial existem quatro candidatos. Os votos são informados por meio
# de código. Os códigos utilizados são:
# 1 , 2, 3, 4 - Votos para os respectivos candidatos (você deve montar a tabela ex: 1 - Jose/ 2-
# João/etc)
# 5 - Voto Nulo
# 6 - Voto em Branco
# Faça um programa que calcule e mostre:
# ▪ O total de votos para cada candidato;
# ▪ O total de votos nulos;
# ▪ O total de votos em branco;
# ▪ A percentagem de votos nulos sobre o total de votos;
# ▪ A percentagem de votos em branco sobre o total de votos. Para finalizar o conjunto
# de votos tem-se o valor zero. 

votos_candidatos = [0, 0, 0, 0]  # Candidatos 1 a 4
votos_nulos = 0
votos_branco = 0

while True:
    voto = int(input("Digite o código do voto (1-4 candidatos, 5 nulo, 6 branco, 0 fim): "))
    if voto == 0:
        break
    elif voto in [1, 2, 3, 4]:
        votos_candidatos[voto - 1] += 1
    elif voto == 5:
        votos_nulos += 1
    elif voto == 6:
        votos_branco += 1
    else:
        print("Código inválido.")

total_votos = sum(votos_candidatos) + votos_nulos + votos_branco

for i, votos in enumerate(votos_candidatos, start=1):
    print(f"Candidato {i}: {votos} votos")

print(f"Votos nulos: {votos_nulos}")
print(f"Votos em branco: {votos_branco}")

if total_votos > 0:
    perc_nulos = (votos_nulos / total_votos) * 100
    perc_branco = (votos_branco / total_votos) * 100
    print(f"Percentual de votos nulos: {perc_nulos:.2f}%")
    print(f"Percentual de votos em branco: {perc_branco:.2f}%")
