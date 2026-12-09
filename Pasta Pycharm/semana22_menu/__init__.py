def pontilhado():
    return('_'*46)

def cabeçalho(txt):
    print(pontilhado())
    print(txt.center(46))
    print(pontilhado())

def entrada_int(msg):
    while True:
        try:
            entrada = int(input(msg))
        except (ValueError,TypeError):
            print('ops - entrada inválida')
            continue
        else:
            return entrada

def menu(lista):
    import time
    cabeçalho('Menu das Pizzas')
    c = 1
    for i in lista:
        print(f'{c} - {i}')
        c += 1
    print(pontilhado())

    opc = entrada_int('Escolha uma das opções do \33[1;32m cardápio\33[0m :')
    print(pontilhado())

    match opc:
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
            print('Opção inválida')

    return opc


