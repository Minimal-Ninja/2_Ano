# notas evoluidas

din = dict()
nomes = dict()

sair = str(input('Quer começar a calcular?: '))

while sair.upper() != 'SAIR':
    print('-------------------------------------')
    nomes['nome'] = str(input('Digite o nome do  aluno: '))
    din['nota'] = float(input('Digite a nota do aluno: '))
    qtd = len(din)
    soma = sum(din.values())
    print(f'Quantidade de alunos {qtd}')
    soma = sum(din.values())
    print(soma)
    media = (soma % qtd)
    print(media)
    print('------------------------------------')

    sair = str(input('Quer continuar vendo as notas? Digite SAIR para sair: '))

print(f'A quantidade de alunos é{qtd}')
print('-------------------------------------')
print(f' A soma das notas é {soma}')
print('-------------------------------------')
print(f'A média dos alunos é {media}')

