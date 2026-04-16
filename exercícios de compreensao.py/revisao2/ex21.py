# 21. Escreva um programa que permita a qualquer aluno introduzir, pelo teclado, uma sequência de
# notas (válidas no intervalo de 0 a 10) e que mostre na tela, como resultado, a correspondente
# média aritmética. O número de notas com que o aluno pretenda efetuar o cálculo não fornecido
# ao programa, o qual terminará quando for introduzido um valor que não seja válido como nota
# de aprovação. 

soma = 0
contador = 0

while True:
    nota = float(input("Digite uma nota (0 a 10, ou outro valor para encerrar): "))
    if 0 <= nota <= 10:
        soma += nota
        contador += 1
    else:
        break

if contador > 0:
    media = soma / contador
    print(f"Média das notas válidas: {media}")
else:
    print("Nenhuma nota válida foi informada.")
