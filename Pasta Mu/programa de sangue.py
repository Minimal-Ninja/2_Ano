
#programa de sangue

si = int(input('digite sua idade: '))
sp = float(input('digite seu peso: '))
al = input('voce comeu?: ')

if 18 <= si <= 69 and sp >= 50 and al == 'sim':
    print('vc pode doar sangue')

else:
    print('vc n pode doar sangue')
