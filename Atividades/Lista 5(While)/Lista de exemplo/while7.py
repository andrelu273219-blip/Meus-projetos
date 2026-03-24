cont=0
menor=999
while cont<10:
    peso=float(input('Peso: '))
    altura=float(input('Altura: '))
    nome=input('Nome: ')
    imc= peso/(altura**2)
    if imc<18.5:
        print('Abaixo do peso')
    elif imc<25:
        print('Peso normal')
    elif imc<30:
        print('Acima do peso')
    else:
        print('Obesidade')
    if imc<menor:
        menor=imc
        print('Menor imc:',menor)
    cont=cont+1
print('Menor imc:',menor)
