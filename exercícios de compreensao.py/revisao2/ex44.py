# 44. Crie um programa para a Academia BemMaisFort. Neste programa você deve receber os
# dados de 25 pessoas. Sendo: Idade, Sexo, Altura, Peso. No final o programa deve calcular e imprimir:
# ✓ a idade da pessoa mais velha;
# ✓ a altura do mais alto;
# ✓ o maior peso;
# ✓ a média de Altura e a Média de IMC;
# ✓ porcentagem de Sexo Masculino;
# ✓ porcentagem de Sexo Feminino;

idades = []
sexos = []
alturas = []
pesos = []

for i in range(25):
    print(f"\nPessoa {i+1}:")
    idade = int(input("Idade: "))
    sexo = input("Sexo (M/F): ").upper()
    altura = float(input("Altura (m): "))
    peso = float(input("Peso (kg): "))
    
    idades.append(idade)
    sexos.append(sexo)
    alturas.append(altura)
    pesos.append(peso)

idade_mais_velha = max(idades)
altura_mais_alta = max(alturas)
maior_peso = max(pesos)
media_altura = sum(alturas) / len(alturas)

imcs = [pesos[i] / (alturas[i] ** 2) for i in range(25)]
media_imc = sum(imcs) / len(imcs)

num_masculino = sexos.count("M")
num_feminino = sexos.count("F")
perc_masculino = (num_masculino / 25) * 100
perc_feminino = (num_feminino / 25) * 100

print("\n--- Resultados ---")
print(f"Idade da pessoa mais velha: {idade_mais_velha}")
print(f"Altura do mais alto: {altura_mais_alta} m")
print(f"Maior peso: {maior_peso} kg")
print(f"Média de altura: {media_altura:.2f} m")
print(f"Média de IMC: {media_imc:.2f}")
print(f"Porcentagem Masculino: {perc_masculino:.2f}%")
print(f"Porcentagem Feminino: {perc_feminino:.2f}%")
