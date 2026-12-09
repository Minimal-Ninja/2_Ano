#perguntar 5 perguntas para ver se a pessoa é inocente, suspeita, cumplice e assasino

listasim = []

listanao = []

pergunta1 = str(input('Telefonou para a vítima? Responda com Sim ou Não: '))

if pergunta1.upper() == 'SIM':
    listasim.append(pergunta1)

pergunta2 = str(input('Esteve no local do crime? Responda com Sim ou Não: '))

if pergunta2.upper() == 'SIM':
    listasim.append(pergunta2)

pergunta3 = str(input('Mora perto da vítima? Responda com Sim ou Não: '))

if pergunta3.upper() == 'SIM':
    listasim.append(pergunta3)

pergunta4 = str(input('Devia para a vítima? Responda com Sim ou Não: '))

if pergunta4.upper() == 'SIM':
    listasim.append(pergunta4)


pergunta5 = str(input('Já trabalhou com a vítima? Responda com Sim ou Não: '))
print('-------------------------------------------------------')

if pergunta5.upper() == 'SIM':
    listasim.append(pergunta5)

if len(listasim) < 2:
    print('Inocente')

elif len(listasim) == 2:
    print('Suspeito')

elif len(listasim) == 3 or len(listasim) == 4:
    print('Cúmplice')

else:
    print('Assassino')

