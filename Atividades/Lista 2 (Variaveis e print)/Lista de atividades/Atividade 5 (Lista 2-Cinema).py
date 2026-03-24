#Cadastro do funcionario

N = input('Nome do funcionario: ')
C = int(input('Codigo do funcionario: '))

#Relatorio de horas

Ht = float(input('Horas que trabalhou no mês: '))
Hv = float(input('Valor pago por horas: '))

#Calculo

P = Ht*Hv

#Final
print('              ')
print('Funcionario:',N)
print('Codigo:',C)
print('              ')
print('Irá receber o salario equivalente a R$',format(P,'.2f'))
