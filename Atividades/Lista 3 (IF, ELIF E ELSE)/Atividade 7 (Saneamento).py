tip = input('Tipo de lote: ').lower()
cons = float(input('Consumo de agua em metros cubicos: '))

if tip == 'residencial':
    valor = 5+ (0.05*cons)
    print('A sua conta de agua deu o total de R$:',format(valor,'.2f'))
elif tip == "comercial":
    if cons <= 80:
        valor = 500
        print('A sua conta de agua deu o total de R$:',format(valor,'.2f'))
    elif cons > 80:
        valor = 500 + ((cons - 80) * 0.25)
        print('A sua conta de agua deu o total de R$:',format(valor,'.2f'))
elif tip=="industrial":
    if cons <= 100:
        valor = 800
        print('A sua conta de agua deu o total de R$:',format(valor,'.2f'))
    elif cons >100:
        valor = 800 + ((cons - 100) * 0.04)
        print('A sua conta de agua deu o total de R$:',format(valor,'.2f'))
else:
    print("Tipo de lote desconhecido")


