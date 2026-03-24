print("===== ORGANIZADOR FINANCEIRO =====")

# Salário bruto
salario_bruto = float(input("Digite seu salário bruto: "))

# Cálculo simples do INSS (aproximado)
if salario_bruto <= 1412:
    inss = salario_bruto * 0.075
elif salario_bruto <= 2666.68:
    inss = salario_bruto * 0.09
elif salario_bruto <= 4000:
    inss = salario_bruto * 0.12
else:
    inss = salario_bruto * 0.14

salario_liquido = salario_bruto - inss

# VA (vale alimentação)
va = float(input("Valor do VA: "))
desconto_divida = float(input("Quanto do VA vai pra dívida: "))
recebido_va = va - desconto_divida

# Total disponível no mês
total_mes = salario_liquido + recebido_va

# Listas
nomes = []
valores = []
total_gastos = 0

# Loop de gastos
while True:
    nome = input("\nNome do gasto (ou 'sair' para encerrar): ")
    
    if nome.lower() == "sair":
        break
    
    valor = float(input(f"Valor de {nome}: "))
    
    nomes.append(nome)
    valores.append(valor)
    
    total_gastos += valor

# Cálculos finais
sobra = total_mes - total_gastos
guardar = float(input("\nQuanto deseja guardar: "))
restante = sobra - guardar

# Resultado
print("\n===== SUA PLANILHA =====")

for i in range(len(nomes)):
    print(f"{nomes[i]}: R$ {valores[i]}")

print("----------------------------")
print(f"Salário bruto: R$ {salario_bruto}")
print(f"INSS: R$ {inss:.2f}")
print(f"Salário líquido: R$ {salario_liquido:.2f}")
print(f"Recebido do VA: R$ {recebido_va:.2f}")
print(f"Total no mês: R$ {total_mes:.2f}")
print("----------------------------")
print(f"Total de gastos: R$ {total_gastos:.2f}")
print(f"Sobra do salário: R$ {sobra:.2f}")
print(f"Guardar: R$ {guardar:.2f}")
print(f"Sobra final: R$ {restante:.2f}")