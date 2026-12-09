# Vida do fumante


idade= int(input('informe sua idade: '))
qdf = int(input('informe quantos cigarros vc fuma por dia: '))

tp = (qdf * 10)
pa = (tp * 24)
dia = int(pa / 365)


if qdf > 0:
    print(f' vc perdeu {tp} minutos de vida e {pa} de minutos por ano, o que equivale há {dia} anos')

else:
    print('vc é um cara exemplar')





