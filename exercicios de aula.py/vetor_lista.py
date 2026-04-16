numeros = [12,33,44,7,28,30]
frutas = ["pera","uva","maça","banana"]
x = 0
y = 20
z = 15
print (len(numeros))
print (numeros[1])
print (frutas[2])
print (frutas[3])

while(x < len(numeros)):
    print(numeros[x]) 
    x = x + 1   

if "maça" in frutas:
    print("tem maça")

frutas.append("goiaba")
frutas.append("jaca")
print (frutas)
numeros.sort()
print(numeros)

res = x == 0 and y > 20
print(res)

res = x == 0 or y > 20
print(res)