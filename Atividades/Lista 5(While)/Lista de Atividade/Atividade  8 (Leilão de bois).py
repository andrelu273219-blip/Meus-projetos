'''
cont = Contagem
pesob = Peso do boi
parar = Para parar o programa
menor = Menor peso do boi
maior = Maior peso do boi
peso = Peso total dos bois
'''

cont = 0
pesob = 0
parar = 1
menor = 100000000000000
maior = 0
peso = 0

pesob = float(input('Peso do boi (0 para parar):'))

while pesob != 0:
    if pesob>maior:
                maior=pesob
    if pesob<menor:
            menor=pesob
    cont=cont+1
    peso=pesob+peso
    pesob = float(input('Peso do boi (0 para parar):'))

print('Quantidade de bois vendidos:', cont)

if cont > 0:
    print('Maior peso:', maior)
    print('Menor peso:', menor)
    print('Soma dos pesos:', peso)
    print('Media dos pesos:', format(peso/cont, '.2f'))
else:
    print('Nenhum boi vendido')
    