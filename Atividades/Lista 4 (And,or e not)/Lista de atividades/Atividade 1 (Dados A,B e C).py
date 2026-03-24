a = float(input('Determine o valor de A: '))
b = float(input('Determine o valor de B: '))
c = float(input('Determine o valor de C: '))

soma = (a+b>c and a+c>b and b+c >a)
lados = a>0 and b>0 and c>0
if soma and lados:
    print('É triangulo')
    if a == b and b == c:
        print('Seu triangulo é equilátero')
    elif a == b or b==c or a==c:
        print('Seu triangulo é isósceles')
    else:
        print('Seu triangulo é um escaleno')
else:
    print('Isso não é um triangulo')