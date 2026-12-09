# qual salario, quantos dias ela trabalha e quanto

Salario = float(input('Quanto vc ganha?: '))
Dias = int(input('Quantos dias vc trabalha?: '))
HE = int(input('Quanto vc trabalha por hora extra?: '))

QVGPD = (Salario / (Dias + HE))

print(f' {QVGPD:2F}')
