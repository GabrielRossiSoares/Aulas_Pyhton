# 33. Faça um Programa que peça as quatro notas de 10 alunos, calcule e armazene num vetor a média
# de cada aluno, imprima o número de alunos com média maior ou igual a 7.0. 

medias = []
contador_aprovados = 0

for i in range(10):
    soma = 0
    print(f"\nAluno {i+1}:")
    for j in range(4):
        nota = float(input(f"Digite a {j+1}ª nota: "))
        soma += nota
    media = soma / 4
    medias.append(media)
    if media >= 7.0:
        contador_aprovados += 1

print("\nMédias de cada aluno:", medias)
print(f"Número de alunos com média ≥ 7.0: {contador_aprovados}")
