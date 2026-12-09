# 2 homens e 2 mulheres

h1 = int(input('insira a idade do homem 1: '))
h2 = int(input('inira a idade do homem 2: '))
m1 = int(input('insira a idade da mulher 1: '))
m2 = int(input('insira a idade da mulher 2: '))

soma1 = (h1 + m1)
soma2 = (h1 + m2)
soma3 = (h2 + m1)
soma4 = (h2 + m2)

produto1 = (h1 * m1)
produto2 = (h1 * m2)
produto3 = (h2 * m1)
produto4 = (h2 * m2)

if h1 > h2 and m1 < m2:
    print(f' 1 soma = {soma1} produto = {produto4}')

elif h1 > h2 and m2 < m1:
    print(f' 2 soma = {soma2} produto = {produto3}')

elif h2 > h1 and m1 < m2:
    print(f' 3 soma = {soma3} produto = {produto2}')

elif h2 > h1 and m2 < m1:
    print(f' 4 soma = {soma4} produto = {produto1}')

else:
    print('tente novamente')

