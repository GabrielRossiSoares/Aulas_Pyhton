#   Leia um número real. Se o número for positivo imprima a raiz quadrada. Caso contrário imprima o número ao quadrado


numr = float(input(" Digite Qualquer número podendo ser positivo ou negativo: "))

if numr < 0 :
    print( numr*numr*numr*numr)

else:
    print(numr**(1/2))    
    