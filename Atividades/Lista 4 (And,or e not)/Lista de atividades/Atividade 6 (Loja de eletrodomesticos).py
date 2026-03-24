v1 = int(input('Quantidade de produtos: '))
v2 = float(input('Valor unitario: '))

valor = v1*v2

if valor>1000:
    desc= valor-(valor*0.10)
    print('Você ganhou um desconte de 10%, dando um total de R$:',desc)
else:
    print('Sua comprou ficou no total de R$:',valor)