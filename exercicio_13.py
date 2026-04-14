nome_time1 = input('Qual é o nome do primeiro time? ')
nome_time2 = input('Qual o nome do segundo time? ')

gol_time1 = int(input('Quantos gols o primeiro time marcou? '))
gol_time2 = int(input('Quantos gols o segundo time marcou? '))

if gol_time1 == gol_time2:
    print('EMPATE 🤝')
elif gol_time1 > gol_time2:
    print(f'Resultado: Vitória do {nome_time1} 🏆')
else:
    print(f'Resultado: Vitória do {nome_time2} 🏆')