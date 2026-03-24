salario = float(input('Salario recebido: '))
conta1 = float(input('Valor da conta 1: '))
conta2 = float(input('Valor da conta 2: '))
Valor1 = conta1*1.02
Valor2 = conta2*1.02
print('Valor pago com a conta 1: ',Valor1)
print('Valor pago com a conta 2: ',Valor2)
Vf = salario-(Valor2+Valor1)
print('Restante do salario: ',Vf)
