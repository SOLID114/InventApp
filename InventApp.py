
#Carlos Alberto Bravo Martinez
#Grupo: 213022_26
#Programa: INGENIERÍA EN INTELIGENCIA ARTIFICIAL Y CIENCIA DE DATOS [20371]
#Código Fuente: Autoría propia


# Datos iniciales de los articulos
# Codigo, Nombre, Stock minimo

productos = [
    [101, "Teclado", 15],
    [102, "Mouse", 10],
    [103, "Monitor", 8],
    [104, "Audifonos", 12],
    [105, "Webcam", 10]
]

# Crear  matriz de inventario
inventario = []

print("---------------------------------------")
print("       SISTEMA DE CONTROL DE INVENTARIO")
print("---------------------------------------")

# Solicitar el stock actual de cada producto
for producto in productos:

    codigo = producto[0]
    nombre = producto[1]
    stock_minimo = producto[2]

    stock_actual = int(input(
        "Ingrese el stock actual de " + nombre + ": "
    ))

    # Agregar los datos a la matriz
    inventario.append([
        codigo, nombre, stock_actual, stock_minimo
    ])


# función para calcular el reabastecimiento
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Recorrer la matriz y mostrar resultados
print("\n---------------------------------------")
print("       INFORME DE REABASTECIMIENTO")
print("---------------------------------------")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("\nArticulo:", nombre)
    print("Codigo:", codigo)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)
    print("---------------------------------------")

print("Proceso finalizado.")

