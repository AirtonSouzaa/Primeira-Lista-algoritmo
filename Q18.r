peso_saco_kg = float(input("Peso do saco de ração (kg): "))
quant_gato_g = float(input("Quantidade diária de ração para cada gato (g): "))

# Total de ração consumida em 5 dias para 2 gatos
consumo_total_g = quant_gato_g * 2 * 5

# Converter peso do saco para gramas
peso_saco_g = peso_saco_kg * 1000

restante_g = peso_saco_g - consumo_total_g

print(f"Ração restante no saco após 5 dias: {restante_g} gramas")
