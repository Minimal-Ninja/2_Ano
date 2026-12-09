import time

def area(n1):
    quadrado = n1 * n1
    print(quadrado)
area(5)

print('--------------------------------------------')

def nota(n1):
   if n1 >= 5:
       print('Aluno aprovado')
   else:
       print('Aluno reprovado')

nota(5)

print('----------------------------------------------')

def notas(notinha):
    nota = float(input('Digite sua nota: '))
    if nota >= 5:
       print('Aluno aprovado')

    else:
        print('Aluno reprovado')

notas(0)

print('---------------------------------------------')

def tempinho(numero):
    for i in range(numero):
        print(i + 1)
        time.sleep(1)

tempinho(5)
print('BUUUUUMMMM')
print('--------------------------------------------')

def conversao(celsius):
    return celsius * 9 / 5 + 32

celsius = float(input('Digite o Celsius namoral: '))

fahrenheit = conversao(celsius)

print(fahrenheit)

if fahrenheit >= 50:
    print('Não precisa se agasalhar paizão, dia legal')

else:
    print('Se agasalha bem que hj será frio')




