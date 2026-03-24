
C = int(input("Digite o total de comprimidos disponíveis: "))
P = int(input("Digite o número de pacientes: "))
TP = C // P
TS = C % P
print("Cada paciente receberá:", TP, "comprimidos.")
print("Sobraram:", TS, "comprimidos.")
