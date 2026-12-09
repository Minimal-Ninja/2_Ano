# escreva um programa que receba 1 numero inteiro, em seguida seu programa deve ler este numero e adicionar em uma
#lista. por fim seu programa recebera 1 numero inteiro que deve verificar se el esta na lista

import time

nm = int(input('digite um numero: '))
nl = []

for i in range(nm + 1):
    time.sleep(0.1)
    nl.append(i)
    print(nl)

