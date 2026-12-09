# Autenticação

senha = 'resenha1234'

au = input('digite sua senha: ')

tentativa = ''

tm = 6

while 0 < tm and au != senha:
   au = input(f' Senha incorreta.Voce tem {tm} tentativas restantes: ')
   tm -=1

if tm == 0:
    print('Numero de tentativas excedida. acesso negado')

if au == senha:
    print('Bem vindo Senhor Resenha')


