# lista de numeros

nu = int(input('Digite um número: '))
nl = []

while nu > 0:
    nl.append(nu)
    print('-----------------------------------------------------------------------------------------')
    nu = int(input('Digite um número positivo para adicionar a lista ou um número negativo para mostrar a lista: '))

    if nu <= 0:
        nl.sort()
        print(nl)
