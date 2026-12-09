cardapio = {
    1: {'nome': 'Muzzarela', 'valor': 35.00},
    2: {'nome': 'Atum', 'valor': 40.00},
    3: {'nome': 'Portuguesa', 'valor': 45.00},
    4: {'nome': 'Frango com Catupiry', 'valor': 50.00},
    5: {'nome': 'Abobrinha', 'valor': 67.00},
    6: {'nome': 'Camarão', 'valor': 120.00},
    7: {'nome': 'Feijão', 'valor': 150.00},
    8: {'nome': 'Gamer', 'valor': 250.00},
    9: {'nome': 'Petista', 'valor': 13.00},
    10: {'nome': 'Bolsonarista', 'valor': 22.00},
    11:{'nome': 'Caribe', 'valor': 100.00}
}

def pontilhado(tam=100):
    return '_' * tam


def cabecalho(txt):
    print(pontilhado())
    print(txt.center(46))
    print(pontilhado())


def entrada_int(mensagem):
    while True:
        try:
            entrada = int(input(mensagem))
        except (ValueError, TypeError):
            print('OPS, entrada inválida, tente novamente com um \033[1;32mnúmero inteiro\033[0m')
            continue
        except KeyboardInterrupt:
            print('Ação de interrupção acionada pelo usuário')
            return 0
        else:
            return entrada


def menu(cardapio):
    cabecalho('MENU PRINCIPAL')

    for i, pizza in cardapio.items():
        print(f'{i} - {pizza["nome"]} - R$ {pizza["valor"]:.2f}')
    print()
    print('0 - Finalizar Pedido')
    print(pontilhado())

    opc = entrada_int(
        'Escolha uma das opções numéricas do nosso \033[1;32mdelicioso menu\033[0m: '
    )
    return opc

total = 0
pedido = []

while True:
    cabecalho('Catini´s Pizza')
    opc = menu(cardapio)
    if opc == 0:
        break
    if opc in cardapio:
        pedido.append(cardapio[opc])
        total += cardapio[opc]['valor']
        print(
            f'\n✅ Pizza escolhida: {cardapio[opc]["nome"]}'
        )
        print(
            f'Valor: R$ {cardapio[opc]["valor"]:.2f}'
        )
        print(
            f'Total parcial: R$ {total:.2f}\n'
        )

    else:
        print('\n Opção inválida!\n')


cabecalho('RESUMO DO PEDIDO')

for z in pedido:
    print(
        f'{z["nome"]:<25} R$ {z["valor"]:>6.2f}'
    )

print(pontilhado())
print(f'TOTAL A PAGAR: R$ {total:.2f}')