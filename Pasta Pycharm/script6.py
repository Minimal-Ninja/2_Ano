venda = [
    [1200, 1500, 1100],
    [1000,1300,1400],
    [900,1700,1600],
]

print(venda)
print(f'as vendas do vendedor 1 foram {venda[0][1]}')
print(f'as vendas do vendedor 2 foram {venda[1][0]}')
print(f' as vendas do vendedor 3 foram {venda[2][2]}')
print('-----------------------------------------------------------------')

for i in range(len(venda)):
    print(f' O vendedor {i+1} vendeu estes valores nos meses {sum(venda[i])}')
    for j in range(len(venda[i])):
        print(venda[i][j],end=' + ')

