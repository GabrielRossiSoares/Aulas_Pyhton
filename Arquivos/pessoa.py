class pessoa:
    def __init__(self, nome, cpf, email):
        self.nome = nome
        self.cpf = cpf
        self.email = email


def ola(self):
    print(f"Olá {self.nome}")


def criar_arq(self):
    with open("pessoas.txt", "w") as arq:
        arq.write("")
        arq.close()


def ler_arq(self):
    with open("pessoas.txt", "r") as arq:
        conteudo = arq.readlines()
        for linha in conteudo:
            print(linha)
            arq.clos()


def salvar_arq(self):
    with open("pessoas.txt", "a") as arq:
        arq.write(f"Nome: {self.nome} | CPF: {self.cpf} | E-mail: {self.email}/n")
        arq.close()
