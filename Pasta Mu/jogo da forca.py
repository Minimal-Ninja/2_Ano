# jogo da forca

palavra = 'tecnologia'
letras_descobertas = ['_', '_', '_', '_', '_', '_', '_', '_', '_', '_']
tentativas = 6

print('Bem vindo ao jogo da Forca!')

while tentativas > 0 and '_' in letras_descobertas:
    print('palavra:',''.join(letras_descobertas))

letra = input('Digite uma letra: ')

if letra in palavra:
    for i in range(len(palavra)):
        if palavra[!] = letra print('acertou!')

else:
    tentativas -=
    print('errou
