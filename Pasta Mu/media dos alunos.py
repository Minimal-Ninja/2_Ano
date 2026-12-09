# Média dos alunos

soma = 0
qtd = 0

nota = float(input('Digite a nota do aluno(ou -1 para calcular a média): '))
print(nota)

while nota != -1:
    soma = soma + nota
    qtd = qtd + 1

    nota = float(input('Digite a próxima nota(ou -1 para calcular a média): '))
    print(nota)

if qtd > 0:
    print(20*"-")
    media = soma / qtd
    print(f' Total de notas digitadas: {qtd}')
    print(f' A média da turma é: {media}')

else:
    print('Nenhuma nota foi inserida')
