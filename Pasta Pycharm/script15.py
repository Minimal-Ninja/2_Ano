def mostrar():

    '''Esse Código primeiramente, mostra um Menu com 4 pizzas
    Cada pizza tem seu número e o cliente digitará na entrada o numero da pizza que ele quer'''

    import time

    menu = ['Mussarela - 1',
            'Atum - 2',
            'Banana - 3',
            'Portuguesa - 4']

    print('Menu das pizzas')
    for i in range(4):
        time.sleep(0.5)
        print(menu[i])

    print('-'*40)

    escolha = int(input('Coloque o número da Pizza que voce deseja: '))

    match escolha:
        case 1:
            time.sleep(0.4)
            print('Voce escolheu a pizza de mussarela')
        case 2:
            time.sleep(0.4)
            print('Voce escolheu a pizza de atum')
        case 3:
            time.sleep(0.4)
            print('Voce escolheu a pizza de banana')
        case 4:
            time.sleep(0.4)
            print('Voce escolheu a pizza de portuguesa')

        case _:
            time.sleep(0.4)
            print('Vai se foder')

mostrar()
help(mostrar)