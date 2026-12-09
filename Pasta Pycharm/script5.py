print("Bem vindo Miguel")

print('Bem vindo João Vitor')

print('Bem vindo Hiago')

print('Bem vindo Jhonatan')

print('Bem vindo João Pedro')

def participantes(nome):
    print('Bem vindo', nome)

participantes('neusa')
print('-------------------------------')

def somar(n1, n2):
    soma = n1 + n2
    print(soma)

somar(1, 38)

b2 = ['Jorge', 'Hiago']

def saudacoes(nome):
    print('Bem vindo', nome)

for i in b2:
    saudacoes(i)

def calculadora(n1, n2, op):
    if op == '+':
        print(n1 + n2)

    elif op == '-':
        print(n1 - n2)

    elif op == '*':
        print(n1 * n2)

    elif op == '/':
        print(n1 / n2)

calculadora(1, 2, '*')
