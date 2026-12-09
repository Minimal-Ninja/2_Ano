import time
salário = 2000
fundos = 0
clt = int(input('Voce quer trabalhar quantos meses?: '))
qtd = 0

while clt != 0:
    print('TRABALHANDO MAIS...')
    print('----------------------------------------')
    qtd = qtd + clt
    c = 350 * clt
    l = 150 * clt
    fundos = fundos + (150 * clt)
    salário = (salário * clt) - c - l - fundos
    clt = int(input('Voce quer trabalhar quantos meses? digite 0 pra sair: '))

print('Conseguiu a sua aposentadoria')
print(f'Sua quantidade de meses trabalhados: {qtd}')
print(f'Fundos colocados durante esse tempo: {fundos}')
print(f'Voce rendeu: {salário}')

