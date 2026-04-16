# 40. Crie um programa que apresente um menu de opções para o cálculo das seguintes operações
# entre dois números.
# • adição (opção 1)
# • subtração (opção 2)
# • multiplicação (opção 3)
# • divisão (opção 4).
# • saída (opção 5)
# • programa deve possibilitar ao usuário a escolha da operação desejada, a exibição do resultado
# e a volta ao menu de opções. O programa só termina quando for escolhida a opção de saída
# (opção 5).

while True:
    print("\nEscolha a operação:")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    opcao = int(input("Digite a opção desejada: "))

    if opcao == 5:
        print("Saindo do programa.")
        break
    elif opcao in [1, 2, 3, 4]:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))

        if opcao == 1:
            resultado = a + b
            print(f"Resultado da adição: {resultado}")
        elif opcao == 2:
            resultado = a - b
            print(f"Resultado da subtração: {resultado}")
        elif opcao == 3:
            resultado = a * b
            print(f"Resultado da multiplicação: {resultado}")
        elif opcao == 4:
            if b != 0:
                resultado = a / b
                print(f"Resultado da divisão: {resultado}")
            else:
                print("Erro: Divisão por zero não é permitida.")
    else:
        print("Opção inválida. Tente novamente.")
