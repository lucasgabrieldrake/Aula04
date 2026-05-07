print('''
[1] - Marketing
[2] - Financeiro
[3 a 5] - ADM
[6 a 9] - TI
[10 a 20] - Serviços Gerais
''')

codigo = int(input('Escolha uma opção: '))

match codigo: 
    case 1:
        print('Marketing')
    case 2:
        print('Financeiro')
    case 3 | 4 | 5:
        print('ADM')
    case n if 6 <= n <= 9:
        print('TI')
    case n if 10 <= n <= 20:
        print('Serviços Gerais')
    case _:
        print('Código Inválido')

print('Programa encerrado!')