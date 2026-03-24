P = float(input("Digite seu peso(kg): "))
A = float(input("Digite sua altura(m): "))

imc = P/(A**2)

print('Seu IMC é de',format(imc, '.2f'))
