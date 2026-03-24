nota1 = float(input('Nota do primeiro exame: '))
nota2 = float(input('Nota do segundo exame: '))

media = (nota1+nota2)/2

if (media>=6):
    print('Parabéns, você está aprovado!!')
elif (media>=3):
    print('Você está destinado a fazer o exame')
else:
    print('Você está reprovado')

