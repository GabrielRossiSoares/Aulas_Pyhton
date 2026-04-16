# A nota final de um estudante e calculada a partir de três notas atribuídas entre o intervalo de 0
# até 10, respectivamente, a um trabalho de laboratório, a uma avaliação semestral e a um exame
# final. A média das três notas mencionadas anteriormente obedece aos pesos: Trabalho de
# Laboratório: 2; Avaliação Semestral: 3; Exame Final: 5. De acordo com o resultado, mostre na
# tela se o aluno está reprovado (média entre 0 e 2,9), de recuperação (entre 3 e 5,9) ou se foi
# aprovado. Faça todas as verificações necessárias. 

nota_laboratorio = float(input("Qual a sua nota do laboratório:"))
avaliacao_semestral = float(input("Qual a sua nota da avaliação semestral:"))
exame_final = float(input("Qual a sua nota do exame:"))

# if nota_laboratorio or avaliacao_semestral or exame_final < 0 :
#     print(" Nota inválida")

# else:
#     nota_laboratorio or avaliacao_semestral or exame_final > 10     

peso_lab = nota_laboratorio * 0.2
peso_semestre = avaliacao_semestral * 0.3
peso_exame = exame_final * 0.5

media = (peso_lab + peso_semestre + peso_exame)

if media >= 0 and media <= 2.9:
    print("reprovado")
elif media >= 3 and media <= 5.9 :
    print("recuperação")
else :
    print("aprovado")        







