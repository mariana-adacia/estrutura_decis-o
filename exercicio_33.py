h1 = int(input("Digite a idade do primeiro homem: "))
h2 = int(input("Digite a idade do segundo homem: "))

m1 = int(input("Digite a idade da primeira mulher: "))
m2 = int(input("Digite a idade da segunda mulher: "))

# homens
if h1 > h2:
    homem_velho = h1
    homem_novo = h2
else:
    homem_velho = h2
    homem_novo = h1

# mulheres
if m1 > m2:
    mulher_velha = m1
    mulher_nova = m2
else:
    mulher_velha = m2
    mulher_nova = m1

soma = homem_velho + mulher_nova
produto = homem_novo * mulher_velha

print(f"Soma: {soma}")
print(f"Produto: {produto}")