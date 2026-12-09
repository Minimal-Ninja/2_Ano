# notas do pessoal da mesa

notas_resenha = dict()

notas_resenha['Miguel']=8
notas_resenha['Jv']=8
notas_resenha['hiago']=8
notas_resenha['joaoH']=8
notas_resenha['joaoP']=8

print(notas_resenha)
print(notas_resenha.values())
soma = sum(notas_resenha.values())
print(soma)
qtd = len(notas_resenha)
print(qtd)
media = (soma % qtd)
print(media)
