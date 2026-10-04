# Aqui indicamos el consumo del usuario por mes
consumo=float(input("Ingrese el consumo de KWh por mes:"))

# Costo base por consumo de KWh
costo= 320.5

# Calculamos el valor base
valorbase=consumo*costo

# aqui comenzamos a clasificar segun su consumo y se aplica el ajuste correspondiente
if consumo < 150:
  categoria="Bajo consumo"
  porcentaje=5
  valorfinal=valorbase*0.95
  ajuste="Descuento del 5%"

elif consumo <= 350:
  categoria="Consumo medio"
  porcentaje=0
  valorfinal=valorbase
  ajuste="Sin ajuste"

else:
  categoria="Alto consumo"
  porcentaje=12
  valorfinal=valorbase*1.12
  ajuste="Recargo aplicado del 12%"

  # Aclaracion para el caso de la asignacion decimos que si es menor a 150 se le da un descuento del 5% si es igual o menor a 350 no se aplica nada pero si es mayor al 350 se le aplica un recargo del 12%
  

#Resultados de la facturacion
print(f"Categoria: {categoria}")
print(f"Valor Base: ${valorbase:,.2f}")
print(f"Ajuste: {ajuste}")
print(f"Valor Final: ${valorfinal:,.2f}")