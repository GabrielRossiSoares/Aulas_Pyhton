# Seu João precisa fazer um empréstimo automático no aplicativo, o banco aprova a transação de
# acordo com as seguintes condições: Leia o salário de um trabalhador e o valor da prestação de
# um empréstimo. Se a prestação for maior que 20% do salário imprima: Empréstimo não
# concedido, caso contrário imprima: Empréstimo concedido. 



trabalhador= float(input("Digite seu salário: R$"))
prestação= float(input("Digite o valor da prestação: R$"))

condição = trabalhador*0.20

if prestação > condição:
    print("Empréstimo não concedido")
else: print("empréstimo concedido")    


