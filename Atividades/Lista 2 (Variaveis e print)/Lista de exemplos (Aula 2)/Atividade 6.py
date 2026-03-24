nota1 = float(input('Nota do primeiro exame: '))
nota2 = float(input('Nota do segundo exame: '))
print()
media = (nota1+nota2)/2

print ('Sua média é de',format(media,'.1f'))
print()
if (media>=6):
    print('Parabéns, você está aprovado!!')
elif (media>=3):
    print('Você está destinado a fazer o exame')
    nf = float(input('Nota do seu exame final: '))
    if (nf>=6):
        print('Vocé está aprovado pelo o exame final')
    else:
        print('Você reprovou no exame final')
else:
    print('Você está reprovado')