prof = input('Qual sua profissão: ')
mini = input('Você deseja fazer minicursos (s/n): ')
trad = input('Você precisa de tradução simultânea (s/n): ')

if prof == 'estudante' or prof == 'professor':
    valor = 100
elif prof == 'profissional':
    valor = 150
else:
    print("Profissão inválida.")

if mini == 's':
    valor += 50

if trad == 's':
    valor += 20

print('Você pagará R$:', format(valor, '.2f'))