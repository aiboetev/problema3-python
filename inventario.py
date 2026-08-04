
# CONSTANTES
# Definen la posición de cada dato dentro de cada fila de la matriz.

CODIGO = 0
NOMBRE = 1
STOCK_ACTUAL = 2
STOCK_MINIMO = 3



# MATRIZ DE INVENTARIO
# Cada fila representa un artículo:
# [Código, Nombre, Stock actual, Stock mínimo requerido]

inventario = [
    ["A001", "Teclado USB",          8,  10],
    ["A002", "Mouse óptico",         15,  5],
    ["A003", "Monitor 24 pulgadas",  2,   6],
    ["A004", "Cable HDMI",           0,   4],
    ["A005", "Disco SSD 480GB",      12,  12],
    ["A006", "Webcam HD",            3,   8],
]



# Calcula la cantidad exacta a pedir
# Recibe el stock actual y el stock mínimo requerido de un artículo
# y devuelve la cantidad exacta que debe pedirse.

# - Si stock_actual < stock_minimo -> se pide la diferencia
# - Si stock_actual >= stock_minimo -> no se pide nada (0)

def calcularCantidadNecesaria(stockActual, stockMinimo):

    if stockActual < stockMinimo:
        cantidadPedir = stockMinimo - stockActual
    else:
        cantidadPedir = 0

    return cantidadPedir



# Recorre la matriz de inventario y devuelve una nueva lista con
# el nombre de cada artículo y la cantidad que debe pedirse.

def generarReporteReabastecimiento(matrizInventario):

    reporte = []

    # Recorre cada fila (artículo) de la matriz
    for articulo in matrizInventario:
        nombre = articulo[NOMBRE]
        stockActual = articulo[STOCK_ACTUAL]
        stockMinimo = articulo[STOCK_MINIMO]

        cantidad = calcularCantidadNecesaria(stockActual, stockMinimo)

        reporte.append([nombre, cantidad])

    return reporte



# Muestra el resultado en la pantalla

def mostrarReporte(reporte):
    print('\n')
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)
    print(f"{'Artículo':<30}{'Cantidad a pedir':>20}")
    print("-" * 50)

    for fila in reporte:
        nombre = fila[0]
        cantidad = fila[1]

        print(f"{nombre:<30}{cantidad:>20}")

    print("=" * 50)



# Función main

def main():
    reporte = generarReporteReabastecimiento(inventario)
    mostrarReporte(reporte)


main()
