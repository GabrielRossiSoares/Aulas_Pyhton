class Aluno:
    def __init__(self, nome=None, ra=None):
        self.nome = nome
        self.ra = ra


class Universidade:
    def __init__(self, nome):
        self.nome = nome
        self.alunos = []  # lista de alunos que frequentam a universidade

    def adcionar_aluno(self, aluno):
        self.alunos.append(aluno)


a1 = Aluno("João", "1234")
a2 = Aluno("Maria", "5678")

a3 = Aluno()


a3.nome = input("NOME ")
a3.ra = input("RA ")


faculdade = Universidade("Faculdade Insted")
faculdade.adcionar_aluno(a1)
faculdade.adcionar_aluno(a2)
faculdade.adcionar_aluno(a3)

print(f"Alunos da {faculdade.nome}")
for aluno in faculdade.alunos:
    print(f"Nome: {aluno.nome} - RA: {aluno.ra}")
