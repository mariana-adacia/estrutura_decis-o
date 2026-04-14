temperatura = int(input("Digite a temperatura: "))

if temperatura >= 1000:
    print("Valor inválido")
else:
    if temperatura <= 500:
        print("Temperatura Inválida")
    elif temperatura < 700:
        print("Aquecimento Ligado em 100%")
    elif temperatura < 735:
        print("Aquecimento Ligado em 50%")
    elif temperatura <= 780:
        print("Aquecimento Desligado")
    else:
        print("Superaquecimento")