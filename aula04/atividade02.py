# Perguntar ao usuário/a: O valor da compra e a forma de pagamento. 
#Caso o valor da compra, seja maior que R$ 250,00 e a forma de pagamento PIX: 
#Aplicar um desconto de 16%. 
#Exibir o valor final com o desconto aplicado. 
#Caso qualquer uma dessas condições não seja atendida: 
#Exibir o valor original da compra (sem desconto)

Compra = float(input(f'Informe o valor da compra: '))
Pagamento = input('Qual a forma de pagamento? ').strip().upper()

if Pagamento == 'PIX' and Compra > 250:
    desconto = Compra * 0.16
    valor_final = Compra - desconto
    print(f'Valor final com desconto R${valor_final:.2f} ')

else:
    print(f'Sua compra ficou no valor de R${Compra:.2f} ')