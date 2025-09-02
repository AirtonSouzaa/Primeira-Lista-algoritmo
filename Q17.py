# Saldo inicial é zero
saldo = 0

# Depósito do salário
salario = float(input("Digite o valor do salário depositado: "))
saldo += salario

# Primeiro cheque
cheque1 = float(input("Valor do primeiro cheque: "))
cpmf1 = cheque1 * 0.0038
saldo -= (cheque1 + cpmf1)

# Segundo cheque
cheque2 = float(input("Valor do segundo cheque: "))
cpmf2 = cheque2 * 0.0038
saldo -= (cheque2 + cpmf2)

print("Saldo atual:", saldo)
