professor1_horas = float(input('Horas do professor 1: '))
professor1_valor = float(input('Valor por hora do professor 1: '))

professor2_horas = float(input('Horas do professor 2: '))
professor2_valor = float(input('Valor por hora do professor 2: '))

salario1 = professor1_horas * professor1_valor
salario2 = professor2_horas * professor2_valor

if salario1 > salario2:
    print('O salário do professor 1 é maior.')
elif salario2 > salario1:
    print('O salário do professor 2 é maior.')
else:
    print('Os dois professores têm o mesmo salário.')