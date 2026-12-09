# alcool e gasolina

litro = float(input("digite quantos litros voce usou: "))
tipo = input("digite o tipo, a para alcool e g para gasolina: ")

if tipo == 'a':
    preco = 4.90
if litro <= 20:
    desconto = 0.03

elif litro > 20:
    desconto = 0.05

elif tipo == 'g':
    preco = 6.30

elif litro <= 20:
    desconto = 0.04

else:
    desconto = 0.06

valor = (litro * preco)
valorf = valor - (valor * desconto)

print(f' o valor a ser pago é de R${valorf}')
