
# Definicion de los parametros de la promocion
categoria_objetivo = "Bebidas"
umbral = 10000
descuento = 0.15

# Matriz de productos: nombre, categoria y precio base
productos = [
    ["Limonada natural", "Bebidas", 12000],
    ["Cafe americano", "Bebidas", 8000],
    ["Hamburguesa clasica", "Comidas", 25000],
    ["Jugo de naranja", "Bebidas", 15000],
    ["Pizza personal", "Comidas", 30000],
    ["Te frio", "Bebidas", 11000]
]

# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        valor_descuento = precio_base * descuento
        precio_final = precio_base - valor_descuento
    else:
        precio_final = precio_base

    return precio_final

# Recorrer la matriz y mostrar los resultados
for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("--------------------------------")
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", format(precio_base, ",.0f"))
    print("Precio final: $", format(precio_final, ",.0f"))
