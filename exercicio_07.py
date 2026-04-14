ano_atual = 2026
ano_nascimento = int(input('Digite seu ano de nascimento: '))

if  ano_nascimento > ano_atual:
     print('O ano digitado é inválido!')
else:
    idade = ano_atual - ano_nascimento
    print(f'Sua idade é {idade} anos')
    