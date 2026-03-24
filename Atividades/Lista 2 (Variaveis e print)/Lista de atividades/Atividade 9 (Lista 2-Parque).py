#Introdução

''' Ia= Igressos Adultos
    Ii= Igressos Infantis
    Pa= Preço Adulto'''

Ia = int(input('Quantidade de igressos para adultos: '))
Ii = int(input('Quantidade de igressos para crianças: '))
Pa = float(input('Valor do ingresso para adulto: '))


#Calculo

Vc = (Pa*0.60)*Ii
Va = Ia*Pa
Vt = Va+Vc

#Final
print()
print('O valor total arrecado é de R$:',format(Vt, '.2f'))

      