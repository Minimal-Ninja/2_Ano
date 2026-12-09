# algoritimo de ra e afins

nome = input('digite o seu nome: ')
ra = int(input('digite sua matricula/RA: '))
area = input('digite a area desejada: ')
idade = int(input('digite sua idade: '))
ra2 = len(str(abs(ra)))
nome2 = len(nome)

pi = (nome2 + ra2 + idade)


if ra2 != 9 and nome2 < 2:
    print('tente novamente')


elif ra2 == 9 and nome2 > 2 and pi % 2 == 0:
    print(f' Seu nome é: {nome}. sua idade é: {idade}. Sua matricula é: {ra}. Voce deseja estar nessa area: {area}. E a soma dos caracteres de seu Nome + seu RA é par')

else:
    print(f' Seu nome é: {nome}. sua idade é: {idade}. Sua matricula é: {ra}. Voce deseja estar nessa area: {area}. E a soma dos caracteres de seu Nome + seu RA é impar')
