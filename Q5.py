salario = float(input("Digite o salário: "))
percentual = float(input("Digite o percentual de aumento (%): "))

valor_aumento = salario * (percentual / 100)
novo_salario = salario + valor_aumento

print("Valor do aumento:", valor_aumento)
print("Novo salário:", novo_salario)
