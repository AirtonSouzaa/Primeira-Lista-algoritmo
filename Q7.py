salario_base = float(input("Digite o salário-base: "))

gratificacao = 50
imposto = salario_base * 0.10

salario_receber = salario_base + gratificacao - imposto
print("Salário a receber:", salario_receber)
