# Teste para duas situações
# setor A e Tempo de Casa, minimo de 3 anos (18%)
#Caso ao contrário 9%
# Entradas
tempo = float(input('Informe o tempo de casa: '))
setor = input('Informe o setor: ').strip().upper()
salario = float(input('Informe o salário: '))

if setor == 'A' and tempo >= 3: #AND(E) - OR(OU)
    # aumento
    aumento = salario *0.18
    novo_salario = salario + aumento
else:
    aumento = salario * 0.09
    novo_salario = salario + aumento

print(f'Aumento de {aumento:.2f}')
print(f'Novo salario {novo_salario:.2f}')