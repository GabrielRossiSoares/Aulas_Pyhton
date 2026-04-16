#     Crie um programa que receba dois números e mostre o maior, assim como a diferença existente
#     entre ambos. Se por acaso, os dois números forem iguais, imprima a mensagem: Números iguais. 




num1 = int(input("Digite um número:"))
num2 = int(input("Digite um número:"))

if num1 > num2:
    print(num1)
    print(num1-num2)
elif num2 >num1:
    print(num2)
    print(num2-num1)
else:
    print("Números iguais")        