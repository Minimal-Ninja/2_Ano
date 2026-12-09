cardapio = {
    1: {'nome': 'Hambúrguer', 'valor': 35.00},
    2: {'nome': 'Batata Frita', 'valor': 15.00},
    3: {'nome': 'Combo Batata e Hambúrguer', 'valor': 45.00},
    4: {'nome': 'Refrigerante qualquer', 'valor': 10.00},
    5: {'nome': 'Combo Batata, Hambúrguer e Refrigerante grande', 'valor': 67.00}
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

    for i, lanche in cardapio.items():
        print(f'{i} - {lanche["nome"]} - R$ {lanche["valor"]:.2f}')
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
    cabecalho('Catini´s')
    opc = menu(cardapio)
    if opc == 0:
        break
    if opc in cardapio:
        pedido.append(cardapio[opc])
        total += cardapio[opc]['valor']
        print(
            f'Lanche escolhido: {cardapio[opc]["nome"]}'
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
        f'{z["nome"]} R$ {z["valor"]}'
    )

print(pontilhado())
print(f'TOTAL A PAGAR: R$ {total:.2f}')
