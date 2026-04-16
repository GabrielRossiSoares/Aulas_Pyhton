# Crie um programa que receba três números e mostre-os em ordem crescente. 

res = []

n1 = int(input(" Digite um número:"))
res.append(n1)
n2 = int(input(" Digite um número:"))
res.append(n2)
n3 = int(input(" Digite um número:"))
res.append(n3)

res.sort()
print(res)


