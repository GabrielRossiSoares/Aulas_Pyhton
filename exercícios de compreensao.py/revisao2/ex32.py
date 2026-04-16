# 32. Faça um Programa que leia um vetor de 10 caracteres, e diga quantas consoantes foram lidas.
# Imprima as consoantes. 

vogais = "aeiouAEIOU"
consoantes = []

for i in range(10):
    letra = input(f"Digite o {i+1}º caractere: ")
    if letra.isalpha() and letra not in vogais:
        consoantes.append(letra)

print(f"Quantidade de consoantes: {len(consoantes)}")
print("Consoantes digitadas:", consoantes)
