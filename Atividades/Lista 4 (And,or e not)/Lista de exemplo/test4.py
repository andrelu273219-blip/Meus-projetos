n1 = int(input('Digite o primerio numero: '))
n2 = int(input('Digite o segundo numero: '))
n3 = int(input('Digite o terceiro numero: '))

if n1 !=0 and n2 != 0 and n3!= 0:
    print('Todos os numeros são diferentes de zero')
    produto = n1*n2*n3
    if n1 >0 and n2 >0 and n3 >0:
        print('Resultado:',produto)
    elif n1>0 or n2>0 or n3>0:
        soma = n1+n2+n3
        print('Resultado:',soma)
    else:
        media = (n1+n2+n3)/3
        print('Resultado:',media)
else:
    print('Os numeros devem ser diferentes de 0')
