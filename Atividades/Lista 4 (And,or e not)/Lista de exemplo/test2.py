pcd = input('Você é pcd(s/n): ')
id = int(input('Digite sua idade: '))

if pcd=='s' or id>=65:
    print('Você tera atendimento preferencial')
else:
    print('Você tera atendimento normal')