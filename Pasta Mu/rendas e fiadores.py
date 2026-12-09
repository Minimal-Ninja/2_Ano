# Sistema de credito

rendaM = 2500
scoreM = 600
fiadorM = 700

score = int(input("insira seu score: "))
renda = float(input("insira sua renda mensal: "))
fiador = int(input("insira quanto tem seu fiador: "))
emprestimo = float(input("insira quanto quer pegar de emprestimo: "))

if renda > rendaM and score >= scoreM:
    print("vc esta aprovado para receber seu emprestimo")
elif score <= scoreM and fiador > fiadorM and renda > emprestimo:
    print("vc esta aprovado para receber seu emprestimo")
else:
    print("emprestimo negado")
