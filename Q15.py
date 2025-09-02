preco_fabrica = float(input("Preço de fábrica: "))
percent_lucro = float(input("Percentual de lucro do distribuidor (%): "))
percent_impostos = float(input("Percentual de impostos (%): "))

valor_lucro = preco_fabrica * (percent_lucro / 100)
valor_impostos = preco_fabrica * (percent_impostos / 100)
preco_final = preco_fabrica + valor_lucro + valor_impostos

print("Valor do lucro do distribuidor:", valor_lucro)
print("Valor dos impostos:", valor_impostos)
print("Preço final do veículo:", preco_final)
