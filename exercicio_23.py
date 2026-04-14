nota_1 = float(input('Digite a sua primeira nota: '))
nota_2 = float(input('Digite a sua segunda nota: '))

media = (nota_1 + nota_2) / 2

if media >= 9 and media <= 10:
    conceito = 'A'
elif media >= 7.5 and media < 9:
    conceito = 'B'
elif media >= 6 and media < 7.5:
    conceito = 'C'
elif media >= 4 and media < 6:
    conceito = 'D'
else:
    conceito = 'E'

if conceito == 'A' or conceito == 'B' or conceito == 'C':
    resultado = 'APROVADO'
else:
    resultado = 'REPROVADO'

print('Notas:', nota_1, 'e', nota_2)
print('Média:', media)
print('Conceito:', conceito)
print('Resultado:', resultado)