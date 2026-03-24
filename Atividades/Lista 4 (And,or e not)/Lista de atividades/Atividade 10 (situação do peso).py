p = float(input('Digite seu peso(KG): '))
a = float(input('Digite sua altura(M): '))

imc = p/(a**2) 

print('Seu imc é de',format(imc,'.1f'))

if imc < 18.5:
    print('Abaixo do peso')
elif imc <=25:
    print('Peso normal')
elif imc <= 30:
    print('Sobrepeso')
elif imc <=35:
    print('Obesidade grau 1')
elif imc <= 40:
    print('Obesidade grau 2')
else:
    print('Obesidade grau 3')
