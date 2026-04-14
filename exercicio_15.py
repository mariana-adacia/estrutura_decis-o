valor = float(input('Digite o valor do produto: '))

if valor < 20:
    venda = valor + (valor * 0.45)
else:
    venda = valor + (valor * 0.30)

print(f'Valor de venda: R$ {venda:.2f}')