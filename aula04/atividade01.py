# ** Atividade 01: ** 
#Desenvolva um programa que solicite ao usuário o valor do seu salário e o total de vendas realizadas. 
#Se o valor das vendas for maior que R$ 1000,00, o funcionário deve receber um bônus de R$ 100,00. Caso contrário, deve receber um bônus de R$ 20,00. 
#Ao final, o programa deve exibir o salário inicial, o valor do bônus recebido e o salário final atualizado. 

salario_inicial = float(input(f'Qual o valor do seu salário? '))
vendas_realizadas = float(input(f'Quanto você vendeu esse Mês? '))

if vendas_realizadas > 1000:
    bonus = 100
    print(f'Parabéns, você recebeu um bônus de R$100,00')
    salario_final = salario_inicial + bonus 
    print(f'Seu salário final ficou no valor de R$ {salario_final:.2f} ')

else:
    bonus = 20
    print(f'Bom, você recebeu um bônus no valor de R$20,00 ')
    salario_final = salario_inicial + bonus
    print(f'Seu salário final ficou no valor de R$ {salario_final:.2f}')

     
