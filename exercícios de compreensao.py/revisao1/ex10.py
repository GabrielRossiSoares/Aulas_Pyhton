#    Crie um programa que leia um número e, caso ele seja positivo, calcule e mostre:
#    • O número digitado ao quadrado;
#    • A raiz quadrada do número digitado; 




num = float(input(" Digite um número qualquer:"))

if num > 0 :
    print( num * num * num * num )
    print( num ** (1/2))
else:
    print("Número inválido")
