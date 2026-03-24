#Introdução dos valores

'''VpV=Valor para viagem
VpR=Valor para reserva
VpP=Valor para passeio'''

VpV = float(input('Valor disponivel para viagem: '))
VpR = float(input('Valor da reserva do hotel: '))
VpP = float(input('Valor do passeio: '))

#Calculos

''' Vh=Valor do hotel
    Vp=valor do passeio 
    Vt=Valor total restante'''

print('   ')
Vh = (VpR*0.04)+VpR
Vp = (VpP*0.04)+VpP
Vt = VpV-(Vp+Vh)

#Informações
print('   ')
print('Valor total da reserva será de:',Vh)
print('Valor total do passeio será de:',Vp)
print('   ')
print('Restará',Vt,'do valor para fazer a viagem')
