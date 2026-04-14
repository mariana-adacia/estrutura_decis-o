valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))

operacao = int(input("Digite a operação (1-Adição, 2-Subtração, 3-Multiplicação, 4-Divisão): "))

if operacao == 1:
    resultado = valor1 + valor2
    print("Resultado:", resultado)

elif operacao == 2:
    resultado = valor1 - valor2
    print("Resultado:", resultado)

elif operacao == 3:
    resultado = valor1 * valor2
    print("Resultado:", resultado)

elif operacao == 4:
    if valor2 != 0:
        resultado = valor1 / valor2
        print("Resultado:", resultado)
    else:
        print("Não pode dividir por zero!")

else:
    print("Operação inválida!")