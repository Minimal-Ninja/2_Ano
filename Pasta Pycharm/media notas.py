notas = float(input('Insira a nota do aluno: '))
continuar = str(input('Deseja continuar? [S/N] ')).upper()
lista = []
lista.append(notas)

while continuar != 'N':
    notas = float(input('Insira a nota do aluno: '))
    continuar = str(input('Deseja continuar? [S/N] ')).upper()

    lista.append(notas)

print(f' A soma é {sum(lista)}')

media = sum(lista)/len(lista)

if media > 6.9:
    print('---------------------------------')
    print('Sala boa')

else:
    print('Sala ruim')