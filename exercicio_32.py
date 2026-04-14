a = int(input("Digite o primeiro valor: "))
b = int(input("Digite o segundo valor: "))

resto = a % b

if resto == 1:
    resultado = a + b + resto
    print(f"Resultado: {resultado}")

elif resto == 2:
    if a % 2 == 0:
        print("Primeiro valor é par")
    else:
        print("Primeiro valor é ímpar")
        
    if b % 2 == 0:
        print("Segundo valor é par")
    else:
        print("Segundo valor é ímpar")

elif resto == 3:
    resultado = (a + b) * a
    print(f"Resultado: {resultado}")

elif resto == 4:
    if b != 0:
        resultado = (a + b) / b
        print(f"Resultado: {resultado}")
    else:
        print("Não é possível dividir por zero")

else:
    print(f"Quadrado do primeiro: {a**2}")
    print(f"Quadrado do segundo: {b**2}")