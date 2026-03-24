qtmaiores = 0
cont = 0
media = 0
while cont<6:
    nom=input('Digite seu nome: ')
    id=int(input('Sua idade: '))
    if id>=18:
        print(nom,'é maior de idade')
        qtmaiores = qtmaiores+1
    else:
        print(nom,'é menor de idade')
    cont=cont+1
    media = media+id
print(qtmaiores,'são maiores de idade, com media de idade sendo:',media/6)
