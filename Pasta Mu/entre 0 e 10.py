# numero entre 0 e 10

n = int(input('digite um numero entre 0 e 10: '))

while n > 10 or n < 0:
    n = int(input('digite um valor valido: '))

else:
    print(n)
