# Resenhometrô

import time
resenha = 0

sua_resenha = int(input('Qual é o nível da sua resenha?: '))

while resenha < sua_resenha:
    time.sleep(0.000001)
    print(resenha + 1)
    resenha += 1

if sua_resenha >= 50:
    print('sua resenha é forte')

else:
    print('sua resenha é fraca')
