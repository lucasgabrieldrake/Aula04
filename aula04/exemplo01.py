tempo_casa = float(input('Tempo de casa? '))

if tempo_casa >= 5:
    print('Bônus')
else: #se não
    print('Sem bônus')

# -------------------------------
#Verifique o consumo do carro
# Se o consumo for maior que 12 km/L => Carro Econômico
# Menor que 12 Km/L => Não econômico
#Entrada
distância = float(input('Informe a distância percorrida: (km):'))
combustivel = float(input('Combustivel gasto (litros): '))
#Processamento
consumo = distância / combustivel

if consumo >= 12:
    print(f'Veiculo econômico - Consumo de {consumo} Km/L') 
else:
    print(f'Veiculo Não Econômico - Consumo de {consumo} km/L')    
