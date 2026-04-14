estado = input('Digite a sigla do estado: ').upper()

if estado == 'RJ':
    print('Carioca')
elif estado == 'SP':
    print('Paulista')
elif estado == 'MG':
    print('Mineiro')
else:
    print('Outros')