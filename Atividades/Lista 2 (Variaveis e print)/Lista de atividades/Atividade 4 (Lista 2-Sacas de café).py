#Inicio do codigo

Pv = float(input("Preço de venda: "))
Pc = float(input("Preço de custo: "))
sacas = int(input("Sacas de café vendidas: "))

#Calculo final

Lucro = ((sacas*Pv)-Pc)-1200

#Mensagem final

if (Lucro>0):
    print('O lucro final é de R$: ',format(Lucro, '.2f'))
elif (Lucro<0):
    print("O prejuízo é de R$: ",format(Lucro, '.2f'))
else:
    print('Nem lucro nem prejuízo')

    


