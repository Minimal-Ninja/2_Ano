# cadastro dicionario 2

cd = dict()

sair = str(input('Cadastrar nova resenha? Digite SAIR para sair: '))
print('------------------------------------------')

while sair.upper() != 'SAIR':

    cd['Nome']=str(input('Digite o seu nome: '))
    print('------------------------------------------')

    cd['Idade']=int(input('Digite a sua idade: '))
    print('------------------------------------------')

    cd['Telefone']=int(input('Digite o seu telefone: '))
    print('------------------------------------------')

    cd['Endereço']=input('Digite o seu Endereço: ')
    print('------------------------------------------')

    cd['Sexo']=str(input('Digite o seu sexo: '))
    print('------------------------------------------')

    cd['CPF']=int(input('Digite o seu CPF: '))

    for i in sorted(cd.keys()):
        print('-------------------------------------------')
        print( f' {i}: {cd[i]}')

    print('------------------------------------------')
    sair = str(input('Voce quer sair do cadastramento? Digite SAIR para sair: '))

print('------------------------------------------')
print('Cadastro feito, obrigado pela resenha')

