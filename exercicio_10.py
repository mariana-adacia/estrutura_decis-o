nota1 = float(input('Digite sua nota: '))
nota2 = float(input('Digite a outra nota: '))

media = (nota1 + nota2)/2

if media >= 7:
    print(f'Parabéns você foi aprovado! sua média foi {media}')
else: 
    print(f'sua média foi {media} terá que fazer um exame')

    exame = float(input('Digite sua nota do exame: '))
    nota_final = (exame + media)/2

    if nota_final >=5:
        print('APROVADO!')
    else:
        print('REPROVADO!') 