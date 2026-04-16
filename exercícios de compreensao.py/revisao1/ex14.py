#   Crie um programa que leia 2 notas de um aluno, verifique se as notas são válidas e exiba na tela
#   a média destas notas. Uma nota valida deve ser, obrigatoriamente, um valor entre 0.0 e 10.0,
#   onde caso a nota não possua um valor válido, este fato deve será informado ao usuário e o
#   programa termina.


nota1 = float(input("Qual a sua nota1:"))
nota2 = float(input("Qual a sua nota2:"))


if nota1 < 0 or nota1 > 10:
    print("As suas notas são inválidas")
elif nota2 < 0 or nota2 > 10:
    print("As suas notas são inválidas")
else:
    print("Notas válidas")
    media = nota1
    print("A sua média é:", media)
