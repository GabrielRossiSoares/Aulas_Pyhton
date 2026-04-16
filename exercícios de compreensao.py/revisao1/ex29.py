# 29. Leia a distância em Km e a quantidade de litros de gasolina consumidos por um carro em um
# percurso, calcule o consumo em Km/l e escreva uma mensagem de acordo com a tabela abaixo:
# CONSUMO (Km/l) MENSAGEM
# menor que -> 8 -> Venda o carro!
# entre -> 8 e 14 -> Econômico!
# maior que -> 12 -> Super econômico! 

def consumo_carro(distancia, litros):
    consumo = distancia / litros 
    
    if consumo < 8:
        return f"Consumo: {consumo:.2f} Km/l → Venda o carro!"
    elif consumo <= 12:
        return f"Consumo: {consumo:.2f} Km/l → Econômico!"
    else:  
        return f"Consumo: {consumo:.2f} Km/l → Super econômico!"


print(consumo_carro(200, 30)) 
print(consumo_carro(200, 20)) 
print(consumo_carro(240, 15)) 