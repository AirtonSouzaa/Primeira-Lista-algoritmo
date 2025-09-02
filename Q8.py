deposito = float(input("Digite o valor do depósito: "))
taxa_juros = float(input("Digite a taxa de juros (%): "))

rendimento = deposito * (taxa_juros / 100)
total = deposito + rendimento

print("Rendimento:", rendimento)
print("Valor total após rendimento:", total)
