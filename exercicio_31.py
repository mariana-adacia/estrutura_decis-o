opcao = int(input("Digite um valor: "))
a = float(input("Digite o primeiro valor: "))
b = float(input("Digite o segundo valor: "))

if opcao == 0:
    resultado = a + b
    print(f"Soma: {resultado}")
elif opcao == 1:
    resultado = a - b
    print(f"Subtração: {resultado}")
elif opcao == 2:
    resultado = a * b
    print(f"Multiplicação: {resultado}")
elif opcao == 3:
    resultado = a / b
    print(f"Divisão: {resultado}")
elif opcao == 4:
    resultado = (a + b) / 2
    print(f"Média: {resultado}")
else:
    print("Valor errado. Programa encerrado sem cálculos")