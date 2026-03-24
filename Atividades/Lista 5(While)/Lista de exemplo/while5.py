cont = 0
qt = 0
soma = 0
neg = 0
qtneg = 0
while cont < 6:
    valor = int(input("valor: "))
    if valor > 0:
        print('POSITIVO')
        soma = soma+valor
    elif valor < 0:
        print('negativo')
        neg = neg+valor
        qtneg = qtneg+1
    else:
        print('Igual a zero')
        qt = qt+1
    cont = cont+1
print('Quantidade de zeros',qt)
print('Soma:', soma)
if qtneg!=0:
    media = neg / qtneg
    print('Media', media)
