#Introdução

N = input('Digite seu nome: ')
Fo = float(input('Nota do fórum: '))
Pro = float(input('Nota do projeto: '))
Pf = float(input('Nota da prova final: '))

#Calculos

Mediaf = ((Fo*2)+(Pro*3)+(Pf*5)) / 10

#Mensagem final

print(N,'obteve a média final de',format(Mediaf,'.2f')) 

