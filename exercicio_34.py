num = int(input("Digite um número de 4 dígitos: "))

if num >= 1000 and num <= 9999:
    parte1 = num // 100
    parte2 = num % 100

    soma = parte1 + parte2

    if soma ** 2 == num:
        print("O número atende à característica")
    else:
        print("O número NÃO atende à característica")
else:
    print("Número inválido")