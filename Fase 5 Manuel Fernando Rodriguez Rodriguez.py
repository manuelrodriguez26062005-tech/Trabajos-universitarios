def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * 0.85
    return precio_base


productos = [
    ["Hamburguesa Especial", "Comida Rapida", 25000],
    ["Pizza Familiar", "Comida Rapida", 45000],
    ["Jugo Natural", "Bebidas", 8000],
    ["Gaseosa", "Bebidas", 5000],
    ["Helado", "Postres", 12000],
    ["Torta de Chocolate", "Postres", 18000]
]

categoria_objetivo = "Comida Rapida"
umbral = 20000

print("PROMOCION DEL RESTAURANTE")
print("-" * 60)

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral
    )

    print(f"Producto: {nombre}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("-" * 60)