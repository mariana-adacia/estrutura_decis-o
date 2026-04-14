nota1 = float(input('Nota da primeira avaliação: '))
nota2 = float(input('Nota da segunda avaliação: '))

media = (nota1 + nota2)/2 

if media >= 6:
    print(f'Parabéns você foi aprovado, sua média foi de {media}')
else:
    print(f'Não aprovado! sua média foi {media}')