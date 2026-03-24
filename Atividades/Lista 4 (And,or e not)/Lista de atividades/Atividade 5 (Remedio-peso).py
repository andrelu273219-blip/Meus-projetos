id = int(input('Digite sua idade: '))
peso = float(input('Digite seu peso: '))

if id>=12: 
    if peso<=60:
        print('Tomar 30 gotas')
    elif peso>60:
        print('Tomar 40 gotas')
elif id<12:
    if peso<=10 and peso>0:
        print('Tomar 5 gotas')
    elif peso<=20 and peso>0:
        print('Tomar 10 gotas')
    elif peso<=30 and peso>0:
        print('Tomar 15 gotas')
    elif peso>30 and peso>0:
        print('Tomar 20 gotas')
else:
    print('Erro')


