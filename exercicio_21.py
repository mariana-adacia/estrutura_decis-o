valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
valor3 = float(input("Digite o terceiro valor: "))

if valor1 < valor2 and valor1 < valor3:
    soma = valor2 + valor3
elif valor2 < valor1 and valor2 < valor3:
    soma = valor1 + valor3
else:
    soma = valor1 + valor2

print("A soma dos dois maiores valores é:", soma)