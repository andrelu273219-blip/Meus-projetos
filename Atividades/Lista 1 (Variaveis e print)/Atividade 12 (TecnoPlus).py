nome = input('Nome completo: ')
email = input('Email: ')
print('Parabéns',nome,'! Seu cadastro foi realizado com sucesso.Você ganhou um cupom de 10% para sua primeira compra.')
valor = float(input('Valor total da compra: '))
dc = valor*0.10
valorf = valor - dc
print('O valor total sua compra é R$ ' ,valor,'com o cupom de desconto, você terá um desconto de R$ ',
      dc,', e o valor final a ser pago será de R$ ',valorf,)

