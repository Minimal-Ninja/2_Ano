# votos para eleição

votos = dict()

votos['joao']=100
votos['miguel']=2
votos['JV']=69
votos['Hiago']=1
votos['JH']=100
votos['Jhonatan']=1

print(votos)
print(votos.values())
soma = sum(votos.values())
print(soma)
qtd = len(votos)
print(qtd)
media = (soma % qtd)
print(media)
