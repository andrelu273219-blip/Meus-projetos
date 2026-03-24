n1 = float(input('Numero 1: '))
n2 = float(input('Numero 2: '))
n3 = float(input('Numero 3: '))
num0 = 0
if n1 !=0 and n2 != 0 and n3 !=0:
    print('Todos os numeros são diferentes de zero')
    if n1>0 and n2>0 and n3>0:
        print('O produto dos numeros é:', n1*n2*n3)
    elif n1>0 or n2>0 or n3>0:
        print('A soma dos numero é:',n1+n2+n3)
    elif n1<0 and n2<0 and n3<0:
        print('A media dos numeros é: ', (n1+n2+n3)/3)
else:
    print('Nem todos numero são diferentes de zero')
    if n1==0:
        num0 = num0+1
    if n2==0:
        num0 = num0+1
    if n3==0:
        num0 = num0+1
    print('A quantidade de numero igual a zero é de:',num0)
        
       

