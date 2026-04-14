opcao = int(input('Digite o primeiro valor: '))
valor_a = float(input('Digite o segundo valor: '))
valor_b = float(input('Digite o terceiro valor: '))
valor_c = float(input('Digite o quarto valor: '))

if opcao < 0:
    opcao = opcao * -1

if opcao == 1:
    lista = [valor_a, valor_b, valor_c]
    lista.sort()
    print(lista)

elif opcao == 2:
    lista = [valor_a, valor_b, valor_c]
    lista.sort(reverse=True)
    print(lista)

elif opcao == 3:
    maior = max(valor_a, valor_b, valor_c)
    menor = min(valor_a, valor_b, valor_c)
    meio = valor_a + valor_b + valor_c - maior - menor

    print(menor, maior, meio)

else:
    print("Opção inválida")