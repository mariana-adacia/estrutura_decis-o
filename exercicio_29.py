salario = float(input("Digite o salário: "))

if salario < 10000:
    reajuste = salario * 0.55
elif salario >= 10000 and salario <= 25000:
    reajuste = salario * 0.20
else:
    reajuste = salario * 0.20

novo_salario = salario + reajuste

print(f"Reajuste: R$ {reajuste:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")