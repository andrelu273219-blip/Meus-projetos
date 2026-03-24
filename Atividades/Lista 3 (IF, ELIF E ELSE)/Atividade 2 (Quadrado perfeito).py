#Introdução (Quadrado ou retangulo)

l1 = float(input('Digite o valor do lado 1: '))
l2 = float(input('Digite o valor do lado 2: '))

if (l1==l2):
    print('A figura representada é um quadrado')
else:
    print('A figura representado é um retangulo')
    if l1>l2:
        print('O maior lado é o lado 1, medindo:',l1)
    else: 
        print('O maior lado é o lado 2, medindo:',l2)

    