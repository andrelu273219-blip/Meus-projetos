#Introdução

Vm = float(input('Valor da mensalidade: '))

#Calculo

Pm = Vm*6
Desc = Pm-(Pm*0.12)

#Final

print()
print("O valor pago em 6 meses de mensalidade será de R$:",format(Pm,'.2f'))
print('Se pagar o semestre antecipado o valor será de R$:',format(Desc,'.2f'))
