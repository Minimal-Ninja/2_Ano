#calcular o salario

salario = float(input('Insira um salário de um colaborador: '))

if salario <= 280.00:
    print(f' Seu salário antes do reajuste era de {salario} reais')
    print('O percentual de aumento que será aplicado é de 20%')
    print(f'O valor do aumento será de {salario * 0.20}')
    print(f' Seu novo salario é {salario + (salario * 0.20)}')

elif 280.00 < salario <= 700.00:
    print(f' Seu salário antes do reajuste era de {salario} reais')
    print('O percentual de aumento que será aplicado é de 15%')
    print(f'O valor do aumento será de {salario * 0.15}')
    print(f' Seu novo salario é {salario + (salario * 0.15)}')


elif 700.00 < salario <= 1500.00:
    print(f' Seu salário antes do reajuste era de {salario} reais')
    print('O percentual de aumento que será aplicado é de 10%')
    print(f'O valor do aumento será de {salario * 0.10}')
    print(f' Seu novo salario é {salario + (salario * 0.10)}')

else:
    print(f' Seu salário antes do reajuste era de {salario} reais')
    print('O percentual de aumento que será aplicado é de 5%')
    print(f'O valor do aumento será de {salario * 0.05}')
    print(f' Seu novo salario é {salario + (salario * 0.05)}')