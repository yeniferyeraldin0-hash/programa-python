def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(inventario):
    """Recorre la matriz de inventario e imprime la cantidad a pedir."""
    print("=== REPORTE DE REABASTECIMIENTO ===")
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: pedir {cantidad} unidades")


def main():
    # Matriz: [Código, Nombre, Stock actual, Stock mínimo]
    inventario = [
        ["A001", "Cuaderno", 25, 40],
        ["A002", "Lapicero", 80, 60],
        ["A003", "Borrador", 10, 10],
        ["A004", "Regla",     5, 20],
        ["A005", "Marcador", 30, 15],
    ]
    mostrar_reporte(inventario)


main()
