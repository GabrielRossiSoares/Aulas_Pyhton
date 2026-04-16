#    Leia um número fornecido pelo usuário. Se esse número for positivo, calcule a raiz quadrada do
#    número. Se o número for negativo, mostre uma mensagem dizendo que o número é inválido. 



raiz = int (input(" Digite um número que deseja calcular: "))

if raiz < 0:
    print(" Número inválido")
else:
    raizq = raiz ** (1/2)
    print(" A raiz quadrada do seu número é:",raizq)