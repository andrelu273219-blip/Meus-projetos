num = float(input("Digite seu numero: "))

if (num >0):
    print("Seu numero é positivo")
    dobro = num*2
    print('O dobro do seu numero é:',dobro)
elif (num <0):
    print('Seu numero é negativo')
    if (num % 2==0):
        print('Seu numero é par')
    else: 
        print('Seu numero é impar')
else:
    print('Seu numero é 0')
