n1 = float(input("Digite seu numero: "))
n2 = float(input("Digite seu numero: "))
cod = input('Qual o codigo: ').lower()
if (cod == 'c'):
    if (n1<n2):
        print(n1,',',n2)
    else:
        print(n2,',',n1)
elif (cod == 'd'):
    if (n1>n2):
        print(n1,',',n2)
    else:
        print(n2,',',n1)
else:
    print('Seu codigo é invalido')
                                                                                                                                                