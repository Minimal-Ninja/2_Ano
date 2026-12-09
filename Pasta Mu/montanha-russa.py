# Problema montanha russa

idadeMin = 12
IdadeMax = 70
PesoMax = 80
AltMin = 1.55

idade = int(input('informe sua idade: '))
altura = float(input('informe sua altura: '))
Peso = float(input('informe seu peso: '))

if idadeMin <= idade <= IdadeMax and altura >= AltMin and Peso <= PesoMax:
    print('vc pode andar na montanha-russa')

else:
    print('vaza, voce nao pode entrar no brinquedo')


