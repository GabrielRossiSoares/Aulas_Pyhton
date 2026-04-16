from pessoa import pessoa


pessoa = pessoa("Gabriel", "123456789", "gabriel@gmail.com")

cont = 0

pessoa.ola()
pessoa.criar_arq()


while cont < 4:
    nome = input("Digite seu nome:")
    cpf = input("Digite seu CPF:")
    email = input("Digite seu E-mail:")
    pessoa = pessoa(nome, cpf, email)
    pessoa.salvar_pessoa()
    cont = cont + 1

pessoa.ler_arq()
