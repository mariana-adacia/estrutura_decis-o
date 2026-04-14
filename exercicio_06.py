ano_atual = int(input('Digite o ano atual: '))
ano_nascimento = int(input('Digite o ano que você nasceu: '))

idade = ano_atual - ano_nascimento

if  idade >= 16:
    print('Você já pode votar esse ano!')
else:
    print('Você não tem idade pra votar ainda!')