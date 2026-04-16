# 24. Dados três valores, A, B, C, verificar se eles podem ser valores dos lados de um triangulo, se
# forem, se é um triângulo escaleno, equilátero ou isóscele, considerando os seguintes conceitos:
# • O comprimento de cada lado de um triangulo é menor do que a soma dos outros dois lados.
# • Chama-se equilátero o triângulo que tem três lados iguais.
# • Denominam-se isósceles o triângulo que tem o comprimento de dois lados iguais.
# • Recebe o nome de escaleno o triângulo que tem os três lados diferentes. 

def tipo_triangulo(a, b, c):
    if (a < b + c) and (b < a + c) and (c < a + b):
        if a == b and b == c:
            return "Equilátero"
        elif a == b or a == c or b == c:
            return "Isósceles"
        else:
            return "Escaleno"
    else:
        return "Não é um triângulo"

print(tipo_triangulo(3, 3, 3))  # Equilátero
print(tipo_triangulo(3, 4, 4))  # Isósceles
print(tipo_triangulo(3, 4, 5))  # Escaleno
print(tipo_triangulo(1, 2, 5))  # Não é um triângulo
