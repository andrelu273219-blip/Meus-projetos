QtV = int(input('Quantidade vendida: '))
Gastos = float(input('Gastos para fabricar doces: '))
PcV = float(input('Valor obtido por unidade: '))
LucroF = (QtV*PcV)-Gastos
print('Lucro final com vendas:',LucroF)
Aluguel = LucroF-500
print('Lucro com desconto do aluguel:',Aluguel)