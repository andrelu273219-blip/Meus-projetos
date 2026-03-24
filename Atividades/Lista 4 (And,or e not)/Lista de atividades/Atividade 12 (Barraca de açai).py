tam = input('Qual o tamanho do açaí(P,M e G): ')
valor = 0
ninho = input('Acrescentar leite ninho?(S/N): ')
condesad = input('Acrescentar leite condensado?(S/N): ')
amendo = input('Acrescentar amendoim?(S/N): ')
cereja = input('Acrescentar cereja?(S/N): ')
morango = input('Acrescentar morango?(S/N): ')

if tam=='P':
    valor=10
elif tam=='M':
    valor=15
elif tam=='G':
    valor=20

if ninho=='S':
    valor=valor+2

if condesad=='S':
    valor=valor+1.50

if amendo=='S':
    valor=valor+2.30

if cereja=="S":
    valor=valor+3

if morango=='S':
    valor=valor+2.50
    
print('O total do açai ficou de R$:',format(valor,'.2f'))