#este código é para localizar o CEP
import requests



cep = str(input('Informe seu CEP cara: '))

def consultar_cep(cep):
    url = f'https://viacep.com.br/ws/{cep}/json/'
    resposta = requests.get(url)
    dados = resposta.json()
    return dados

dados = consultar_cep(cep)
print(dados)

def agente_endereco(cep):
    dados = consultar_cep(cep)
    if 'erro' in dados:
        return 'CEP invalido'
    rua = dados['logradouro']
    cidade = dados['localidade']
    estado = dados['uf']
    cep = dados['cep']
    resposta = f'O CEP informado pertence a {rua}, {cidade}, {estado}, {cep}.'
    return resposta

endereco = agente_endereco(cep)
print(endereco)