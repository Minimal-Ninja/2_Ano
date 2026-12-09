notas = [
    [7,8,6],
    [5,9,7],
    [8,6,10]
]

soma = 0

for i in range (len(notas)):
    for j in range(len(notas[i])):
        soma += notas[i][j]
        print(notas[i][j])

print(notas[1][1])
print(f'Soma Total: {soma}')
print(f'A Média: {soma/len(notas)}')
print(f'A quantidade de linhas é: {len(notas)}')
('---------------------------------------------------')

for i in notas:
    print(max(i))
