valor = float(input('Valor total da compra: '))

if valor<100:
    print('O valor total a pagar é de R$:',format(valor,'.2f'),
'Sua compra não terá desconto')
elif valor<=500:
    desc1 = valor-(valor*0.10)
    print('O valor total a pagar é de R$:',format(desc1,'.2f'),
'Sua compra terá desconto o desconto de 10%')
else:
    desc2 = valor-(valor*0.20)
    print('O valor total a pagar é de R$:',format(desc2,'.2f'),
'Sua compra terá desconto o desconto de 20%')