with open('Alunos_ph.txt', 'a', encoding='utf8') as arquivo:
    for i in range(4):
        nome = str(input('Digite o nome do aluno: '))
        arquivo.write(nome + '\n')

def documentar():
    '''Este codigo vai criar um arquivo de texto com 4 nomes'''

with open('Alunos_ph.txt', 'r', encoding='utf8') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

print('tudo certo')

print(documentar.__doc__)
