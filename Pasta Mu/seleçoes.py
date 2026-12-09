# seleçoes
import random

selecoes = ['Brasil', 'França', 'Canada', 'EUA', 'Espanha', 'Uruguai', 'Argentina']

while 'Brasil' in selecoes:
    print('Brasil esta na copa, siuuuuuu')
    print('-------------------------------------')
    fases = input('Brasil continua na copa? sim/nao: ')
    print('             |')
    print('             V')

    if fases == 'nao':
        selecoes.pop(-0)
        print('Brasil foi exterminado')

