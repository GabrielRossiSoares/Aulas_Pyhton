def cadastro(**kwargs):

    for key, value in kwargs.items():
        print(key, value)


# chamada de função com argumentos nomeados
cadastro(nome="gabriel", idade=38, cidade="sp")
