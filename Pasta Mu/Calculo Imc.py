# Calculo IMC

Peso = float(input('insira o seu peso: '))
Altura = float(input('insira sua altura: '))
IMC = (Peso / (Altura * Altura))

print(f' {IMC:2F}')

if IMC > 30:
    print('Obeso')

elif 25 <= IMC <= 29.9:
    print('Acima do peso')

elif 18.5 <= IMC <= 24.9:
    print('Peso Ideal')

else:
    print('Abaixo do peso')
