#Faça um Programa que pergunte em que turno você estuda. Peça para digitar M - Matutino ou
#V- Vespertino ou N - Noturno. Imprima a mensagem "Bom Dia!", "Boa Tarde!" ou "Boa Noite!"
#ou "Valor Inválido!", conforme o caso. 


turno = (input(" Qual o turno que estuda: 'M'-matutino, 'V'- vespertino e 'N'-noturno: ")).upper()

if turno == "M":
    print("Bom dia!")
elif turno == "N":
    print("Boa Noite!")
elif turno == "V":
    print("Boa tarde!")
else:
    print("valor inválido") 


