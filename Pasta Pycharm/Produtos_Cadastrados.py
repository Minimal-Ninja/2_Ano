def mostrar_produto(qtd_produtos):
    print('\n---Menu---')
    print(f'Produtos Cadastradas: {qtd_produtos}')
    print('1 - Cadastrar produto')
    print('2 - Mostrar produto')
    print('3 - Listar produtos')
    print('0 - Sair')

def cadastrar_produto(produtos):
    nome = input('Digite o nome do produto: ')
    for produto in produtos:
        if produto[0].lower() == nome.lower():
            print('--------------------------------')
            print('Esse produto já existe!')
            return
    preco_valido = False
    while not preco_valido:
        preco = float(input('Preco do Produto(maior que zero): '))
        if preco > 0:
            preco_valido = True
        else:
            print('Preço inválido. Digite um número maior que zero.')
    produtos.append((nome, preco))
    print('Produto Cadastrado com sucesso!')

def consultar_produtos(produtos):
    nome_busca = input('Digite o nome do produto: ')
    encontrado = False
    i = 0
    while i < len(produtos):
        if produtos[i][0] == nome_busca:
            print(f' Produto encontrado com sucesso: {produtos[i][0]} - {produtos[i][1]:.2f}')
            encontrado = True
        i += 1
    if not encontrado:
        print('Produto não encontrado')

def listar_produtos(produtos):
    c = 1
    for i in produtos:
        print(f'{c}. {i[0]} - R$ {i[1]:.2f}')
        c += 1
    if not produtos:
        print('Nenhum produto cadastrado')

produtos = []
continuar = True
lista_ordenada = sorted(produtos)

while continuar:
    mostrar_produto(len(produtos))
    opc = input('Escolha uma opção: ')
    if opc == '1':
        cadastrar_produto(produtos)
    elif opc == '2':
        consultar_produtos(produtos)
    elif opc == '3':
        print('===Produtos Cadastrados===')
        listar_produtos(produtos)
        print(' ')
        print(f'Total de produtos Cadastradas: {len(produtos)}')
    elif opc == '0':
        continuar = False
    else:
        print('Opção Inválida')