nota1 = int(input("Qual a sua nota 1 :"))
nota2 = int(input("qual a sua nota 2 :"))
nota3 = int(input("qual a sua nota 3 :"))

med = (nota1 + nota2 + nota3) /3
print("Sua média é:",med)
if med >= 7:
  print("Você está aprovado")
else :
  print("você está reprovado")  