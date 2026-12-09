import random

def adivinho():
    numero = random.randint(1, 1000)
    tentativa = 0

    while True:
        chute = int(input('Digite um numero entre 1 e 1000: '))
        tentativa = tentativa + 1


        if chute == numero:
            print(f'Voce acertou com {tentativa} tentativas')
            break

        elif chute > numero:
            print('O número é MENOR')



        else:
            print('O número é MAIOR')


adivinho()
