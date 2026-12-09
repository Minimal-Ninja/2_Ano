# o cara A vai inesreir os filmes que ele assistiu ano passado, adicionando na lsita,
#e no momemnto que adicionar fim termina a lista e se o filme que o colega B for igual ao filme do colega A vai tirar da lsita

j = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))
jf = []

while j != 'fim':
    jf.append(j)
    print(jf)
    j = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))

print('================================')
print('JOGADOR 1 TERMINOU A LISTA')
print('================================')
print('JOGADOR 2, PREPARE PARA INSERIR')
print('                                 ')

j2 = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))

while j2 != 'fim':
    jf.remove(j2)
    print(jf)
    j2 = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))

    if j2 == j:
        print('Digitou o mesmo jogo que seu amigo, retirando o jogo do amigo')
        print(jf)

print('RESULTADO FINAL')
print(jf)

print('========================================')
print('O JOGO ACABOU, REINICIANDO JOGO')
print('========================================')

j = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))
jf = []

while j != 'fim':
    jf.append(j)
    print(jf)
    j = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))

print('================================')
print('JOGADOR 1 TERMINOU A LISTA')
print('================================')
print('JOGADOR 2, PREPARE PARA INSERIR')
print('                                 ')

j2 = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))

while j2 != 'fim':
    jf.remove(j2)
    print(jf)
    j2 = str(input('Digite um jogo que vc jogou ano passado para adicionar na lista. Digite Fim para terminar a lista: '))

    if j2 == j:
        print('Digitou o mesmo jogo que seu amigo, retirando o jogo do amigo')
        print(jf)


