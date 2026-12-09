# triangulos

l1 = int(input('insira o numero do rpimeiro lado: '))
l2 = int(input('insira o numero do segundo lado: '))
l3 = int(input('insira o numero do terceiro lado: '))

if l1 == l2 and l1 == l3 and l2 == l3:
    print('é equilatero')

elif l1 != l2 and l1 != l3 and l2 != l3:
    print('é escaleno')

else:
    print('é isosceles')
