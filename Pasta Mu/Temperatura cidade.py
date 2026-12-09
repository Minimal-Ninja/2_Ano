# Temperatura cidade
import time

t = float(input('informe a temperatura da cidade: '))
tc = t

while tc <= 10:
    print('Alerta Civil, FRIO EXTREMO')
    tc = tc + 1
    time.sleep(0.5)

else:
    print('======ATUALIZAÇÃO TEMPERATURA======')
    print('Temperatura Estabilizou do Frio')

