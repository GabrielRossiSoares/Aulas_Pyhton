def funcionarios(nome, *args):
    print(nome, "vendeu", sum(args), "Itens")


Garçom = funcionarios("joao", 150, 23, 10)
