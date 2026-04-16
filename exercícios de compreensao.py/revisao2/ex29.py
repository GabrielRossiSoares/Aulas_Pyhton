# 29. Escreva um algoritmo que solicite ao usuário a entrada de 5 números, e que exiba o somatório
# desses números na tela. Após exibir a soma, o programa deve mostrar também os números que
# o usuário digitou, um por linha.

numeros = []

for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

soma = sum(numeros)
print(f"A soma dos números digitados é: {soma}")

print("Os números digitados foram:")
for num in numeros:
    print(num)
