# calculadora

n1 = float(input('digite um numero: '))
n2 = float(input('digite um numero: '))
conta = input('coloque a conta que vc quer: ')

adicao = (n1 + n2)
subtracao = (n1 - n2)
multiplicacao = (n1 * n2)
divisao = (n1 / n2)

if conta == 'adicao' :
    print(adicao)

elif conta == 'subtracao' :
    print(subtracao)

elif conta == 'multiplicacao' :
    print(multiplicacao)

elif conta == 'divisao':
    print(divisao)

else:
    print('tente novamente')
