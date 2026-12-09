#arquivo = open('leiame.txt', 'r', encoding='utf-8')
# R = read W = Write A = Append

# C:/> = Unidade C. D:/> = Unidade D e assim por diante

# Cd = movientar pelos diretórios. dir = Listar o Diretório

with open('leiame.txt', 'r', encoding='utf-8') as arquivo:

    conteudo = arquivo.read()

    print(conteudo)

dados = [
['Ana', 19, 'ADS'],
['Bruno', 21, 'DS'],
['Carla', 20, 'TI']
]
