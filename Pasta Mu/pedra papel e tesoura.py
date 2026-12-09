# brincadeirinhas gostosas

import random
import time

opcao = ['pedra', 'papel', 'tesoura']
opcaocomp = [ 'pedra', 'papel', 'tesoura', 'pedra', 'papel', 'tesoura', 'pedra', 'papel', 'tesoura']

pessoa = str(input('pedra,papel ou tesoura: ').lower())
c = random.choice(opcaocomp)

print('O computador esta escolhendo uma opção...')
time.sleep(2)

if pessoa == c:
    print(f' empate, o computador tambem jogou {c}')

elif pessoa == 'pedra' and c == 'papel' or pessoa == 'tesoura' and c == 'pedra' or pessoa == 'papel' and c == 'tesoura':
    print(f' computador venceu, ele escolheu {c}')

elif pessoa == 'pedra' and c == 'tesoura' or pessoa == 'papel' and c == 'pedra' or pessoa == 'tesoura' and c == 'papel':
    print(f' voce venceu, computador escolheu {c}')

else:
    print('tente novamente')





