# codigo bagulho

valvula = 37
motor = 1387

cod1 = int(input('insira um codigo de peça: '))
cod2 = int(input('insira o segundo codigo de peça: '))

if cod1 == motor or cod1 == valvula and cod2 == motor or cod2 == valvula:
    print('seu codigo esta correto')

else:
    print('deu errado')
