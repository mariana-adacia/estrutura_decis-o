valor_a = float(input('Digite o primeiro valor: '))
valor_b = float(input('Digite o segundo valor: '))
valor_c = float(input('Digite o terceiro valor: '))

if valor_a < valor_b + valor_c and valor_b < valor_a + valor_c and valor_c < valor_a + valor_b:
    
    if valor_a == valor_b == valor_c:
        print("Triângulo equilátero")
        
    elif valor_a == valor_b or valor_a == valor_c or valor_b == valor_c:
        print("Triângulo isósceles")
        
    else:
        print("Triângulo escaleno")
        
else:
    print("Os valores lidos não formam um triângulo")