pro = input('Digite sua profissão: ')
est = input('Digite seu estado: ')

if pro == 'professor' or ('estudante' and est=='tocantins'):
    print('Você ganhará creditos')
else:
    print('Você não receberá credito')