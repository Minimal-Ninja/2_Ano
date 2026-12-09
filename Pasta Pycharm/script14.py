# Primeiro parâmetro = nome dp arquivo
# Segundo Parâmetro = dizer se ele irá ler, escrever, etc
# Terceiro Parâmetro (opcional) = Para ele conseguir ler caracteres que não existem na gringa

conteudo = '''produto,categoria,valor
Notebook,Eletronico,3200.00
Caderno,Papelaria,15.50
Smartphone,Eletronico,1800.00
Caneta,Papelaria,3.00
Tablet,Eletronico,950.00
Mochila,Acessorio,189.90
Fone de Ouvido,Eletronico,299.00
'''

with open('vendas.csv', 'w', encoding='utf-8') as f:
    f.write(conteudo)
    print('Arquivo criado com sucesso!')
    print('------------------------------------------------------------')

total_vendas = 0
with open('vendas.csv', 'r', encoding='utf-8') as f:
    next(f) #pula o cabeçalho
    for linha in f: #
        linha = linha.strip() # strip ele vai pegar o /n no cabeçalho e tira-lo
        if not linha:
            continue # continuará contando linha mesmo que tenha uma linha vazia
        total_vendas += 1
print(f' Total de vendas: {total_vendas}')

print('Produtos Eletronicos:')

with open('vendas.csv', 'r', encoding='utf-8') as f:
    next(f)
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(',') # ele irá separar cada coluna com uma linha, por exemplo: 'Mochila, acessório'
        print(campos)
        produto = campos[0]
        categoria = campos[1]
        if categoria == 'Eletronico':
            print(f' - {produto}')

total = 0.0

with open('vendas.csv', 'r', encoding='utf-8') as f:
    # print(f)
    next(f)
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(',')
        valor = float(campos[2])
        total += valor
        print(f'Total arrecadado:R$ {total:.2f}')
    # O :.2f vai colocar duas casas decimais, por exemplo, se o resultado der 400 como número inteiro, ele colocará 400,00

with open('resultado.txt', 'w', encoding='utf-8') as arquivo_saida:
    arquivo_saida.write(f'Total arrecadado:R$ {total:.2f}')
    print('Resultado salvo em resultado.txt')
    print(arquivo_saida)