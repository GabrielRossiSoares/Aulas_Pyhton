# 26. Leia a idade e o tempo de serviço de um trabalhador e escreva se ele pode ou não se aposentar.
# As condições para aposentadoria são:
# • Ter pelo menos 65 anos,
# • Ou ter trabalhado pelo menos 30 anos,
# • Ou ter pelo menos 60 anos e trabalhado pelo menos 25 anos.

def verificar_aposentadoria(idade, tempo_servico):
    if idade >= 65:
        return "Pode se aposentar"
    elif tempo_servico >= 30:
        return "Pode se aposentar"
    elif idade >= 60 and tempo_servico >= 25:
        return "Pode se aposentar"
    else:
        return "Não pode se aposentar"


# Exemplos de uso:
print(verificar_aposentadoria(65, 20))  # Pode se aposentar
print(verificar_aposentadoria(50, 30))  # Pode se aposentar
print(verificar_aposentadoria(60, 25))  # Pode se aposentar
print(verificar_aposentadoria(59, 24))  # Não pode se aposentar
