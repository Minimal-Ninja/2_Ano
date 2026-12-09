# Este código irá calcular a conversão de real para dolar
def conversao(real): #aqui temos a função que usaremos para o código
    return real * 0.194 #Este return nos ajudará á tirar esta fórmula da função

"""
return = formula que irá sair da fução para o código
real = valor do ral que deseja ser convertido
"""

real = float(input('Digite o valor de Real que deseja converter: ')) #Aqui vc colocará o valor do real que deseja converter
print(f'O valor de R${real} para dólar é de {conversao(real)}') #Por fim ele printara o resultado
