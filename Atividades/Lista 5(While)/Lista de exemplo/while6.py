cont = 0
br = 0
tint = 0
rs = 0
while cont<50:
    tipo = input('Tipo: ')
    if tipo==br:
        br = br+1
    elif tipo==tint:
        tint=tint+1
    elif tipo==rs:
        rs=rs+1
    else:
        print('Erro')
    cont=cont+1
perb = br/(cont*100)
pert = tint/(cont*100)
perr = rs/(cont*100)

print('Percentual branco:',perb)
print('Percentual tinto:',pert)
print('Percentual rose:',perr)