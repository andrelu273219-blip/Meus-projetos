nm = float(input('Digite um numero aleatorio de 1 a 10: '))

import random
na = random.randint(1, 10)

if nm>na:
    print('Seu numero(',nm,')é maior que o numero gerado aleatoriamente(',na,')')  
elif nm==na:   
    print('Seu numero(',nm,')é igual ao numero gerado aleatoriamente(',na,')') 
else:
    print('Seu numero(',nm,')é menor que o numero gerado aleatoriamente(',na,')')   