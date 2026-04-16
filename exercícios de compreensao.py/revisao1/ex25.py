# 25. Escreva o menu de opções abaixo. Leia a opção do usuário e execute a operação escolhida.
# Escreva uma mensagem de erro se a opção for inválida.
# Escolha a opção:
# 1- Soma de 2 números.
# 2- Diferença entre 2 números (maior pelo menor).
# 3- Produto entre 2 números.
# 4- Divisão entre 2 números (o denominador não pode ser zero). 

def menu():
    print("Escolha a opção:")
    print("1 - Soma de 2 números")
    print("2 - Diferença entre 2 números (maior - menor)")
    print("3 - Produto entre 2 números")
    print("4 - Divisão entre 2 números (denominador ≠ 0)")

    opcao = int(input("Digite sua opção: "))

    if opcao >= 1 and opcao <= 4:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))

        if opcao == 1:
            print("Resultado:", n1 + n2)

        elif opcao == 2:
            if n1 > n2:
                print("Resultado:", n1 - n2)
            else:
                print("Resultado:", n2 - n1)

        elif opcao == 3:
            print("Resultado:", n1 * n2)

        elif opcao == 4:
            if n2 != 0:
                print("Resultado:", n1 / n2)
            else:
                print("Erro: divisão por zero não é permitida.")
    else:
        print("Opção inválida.")

menu()
