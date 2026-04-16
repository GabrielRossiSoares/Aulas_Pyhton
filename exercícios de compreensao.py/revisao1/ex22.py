# Crie um programa que calcule e mostre a área de um trapézio. Sabe-se que:


x = float(input("Digite a base maior do trapézio:"))
y = float(input("Digite a base menor do trapézio:"))
z = float(input("Digite a altura do trapezio:"))

if x <= 0 or y <= 0:
    print("Numeros invalidos, devem ser maiores que zero")

else:

    def trapezio(x, y, z):
        res = ((x + y) * z) / 2
        return res

    print("A area do trapezio é:", trapezio(x, y, z))
