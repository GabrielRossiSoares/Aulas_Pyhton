#  Faça um Programa que verifique se uma letra digitada é "F" ou "M".
#  Conforme a letra escreva: F - Feminino, M – Masculino ou Sexo Inválido. 

letra = input("Digite 'F' para Feminino ou 'M' para Masculino: ").upper()

if letra == "F":
    print("F - Feminino")
elif letra == "M":
    print("M - Masculino")
else:
    print("Sexo Inválido")
