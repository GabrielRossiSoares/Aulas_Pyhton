# Em uma empresa paga-se R$ 40,50 a hora e recolhe-se para o imposto de renda 11% dos salários
# acima de R$ 2500,00. Dado o número de horas trabalhadas por um funcionário, informar o valor
# do seu salário líquido. 


hora=40.50
imposto=0.11

total_horas= float(input("Quantos horas Trabalhadas você possui:"))

salario= hora*total_horas
if salario > 2.500 :
    imposto_recolhido= salario*imposto
    salario_liquido= salario-imposto_recolhido
    print("Seu salário líquido é de:",salario_liquido)
else: print("Seu salário é de:",salario )