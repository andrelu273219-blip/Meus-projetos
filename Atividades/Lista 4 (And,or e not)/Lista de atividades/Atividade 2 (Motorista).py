cinto = input("Você está usando cinto(s/n): ")
sobrio = input("Você está sóbrio (s/n): ")
carro = input("O carro está com a revisão em dia(s/n): ")

if cinto == 's' and sobrio == 's' and carro == 's':
    print('Você está em condição para dirigir')
else:
    print('Você não está em condição para dirigir')
