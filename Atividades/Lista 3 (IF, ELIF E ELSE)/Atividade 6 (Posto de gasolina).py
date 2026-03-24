gas = float(input('Quantidade de litros: '))
tip = input('Tipo de combustivel: ')

if tip == 'G':
    valor = gas*7
else:
    valor = gas*5
if  gas > 30:
    pagar = valor-(valor*0.1)
    print('Vai pagar:',pagar)
elif  gas >= 20:
    pagar = valor-(valor*0.05)
    print('Vai pagar:',pagar)
else:
    print('Vai pagar:',valor)
    



