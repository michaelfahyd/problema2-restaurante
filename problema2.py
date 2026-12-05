# Problema 2 - Promociones en el menu de un restaurante

# Matriz con seis productos: nombre, categoria y precio base
menu = [
    ["Gaseosa", "Bebidas", 12000],
    ["Jugo natural", "Bebidas", 15000],
    ["Agua", "Bebidas", 8000],
    ["Hamburguesa", "Comida", 25000],
    ["Pizza", "Comida", 30000],
    ["Cafe", "Bebidas", 11000]
]

# Datos de la promocion
categoria_objetivo = "Bebidas"
umbral = 10000
porcentaje_descuento = 0.15


def calcular_precio(producto):
    """Calcula el precio final segun las condiciones de la promocion."""
    nombre, categoria, precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - porcentaje_descuento)
    else:
        precio_final = precio_base

    return nombre, precio_base, precio_final


# Mostrar los resultados de todos los productos
print("===== PROMOCIONES DEL RESTAURANTE =====")
print("Categoria objetivo:", categoria_objetivo)
print("Umbral de precio: $", format(umbral, ","))
print("Descuento: 15%")
print("---------------------------------------")

for producto in menu:
    nombre, precio_base, precio_final = calcular_precio(producto)

    print("Producto:", nombre)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(precio_final, ",.0f"))
    print("---------------------------------------")
