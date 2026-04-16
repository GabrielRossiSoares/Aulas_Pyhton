# 37. Crie um programa que calcula a associação em paralelo de dois resistores R1 e R2 fornecidos
# pelo usuário via teclado. O programa fica pedindo estes valores e calculando até que o usuário
# entre com um valor para resistência igual a zero. 

while True:
    R1 = float(input("Digite o valor do resistor R1 (0 para encerrar): "))
    R2 = float(input("Digite o valor do resistor R2 (0 para encerrar): "))

    if R1 == 0 or R2 == 0:
        print("Encerrando o programa.")
        break

    Req = 1 / (1/R1 + 1/R2)
    print(f"A resistência equivalente é: {Req:.2f} ohms\n")
