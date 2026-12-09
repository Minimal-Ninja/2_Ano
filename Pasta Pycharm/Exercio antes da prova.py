nomes = '''João Pedro, 16, homem
João Victor, 17, homem
Hiago Walker, 16, homem
Miguel Kyo, 16, homem
Rafa Lima, 18, mulher
Jhonatan Acuna, 16, boliviano'''

with open('nome.csv', 'w', encoding='utf-8') as f:
    f.write(nomes)
    print('Arquivo feito')
    print('--------------------------------------')

with open('nome.csv', 'r', encoding='utf-8') as f:
    conteudo = f.readline()
    print(conteudo)