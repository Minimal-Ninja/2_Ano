texto = 'python'

email = 'joao@gmail.com'

if email.index('@') != -1:
    print('verdadeiro')

else:
    print('falso')

print('---------------------------------')

frutas = ('banana','abacaxi','manga', 'melancia')

print(frutas[1])

print(frutas.index('banana'))

print('--------------------------------')

palavra = 'banana é da Terra'

palavra_corrigida = palavra.replace('a', 'e')
print(palavra_corrigida)

print('------------------------------')

dia = 'Está nublado'

dia_corrigida = dia.replace('nublado', 'ensolarado')
print(dia_corrigida)

data = '2/9/2026'

data_corrigida = data.replace('/', '@')
print(data_corrigida)