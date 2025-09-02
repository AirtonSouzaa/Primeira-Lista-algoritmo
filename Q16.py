horas_trabalhadas = float(input("Número de horas trabalhadas: "))
salario_minimo = float(input("Valor do salário mínimo: "))

valor_hora = salario_minimo / 2
salario_bruto = horas_trabalhadas * valor_hora
imposto = salario_bruto * 0.03
salario_receber = salario_bruto - imposto

print("Salário a receber:", salario_receber)
