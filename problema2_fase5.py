"""
==============================================================================
Programa      : Sistema de gestión de promociones en menú de restaurante
Elaborado por : Jose Fernando Quimbayo Guerra
Institución   : Universidad Nacional Abierta y a Distancia
Facultad      : Escuela de Ciencias Básicas Tecnología e Ingeniería ECBTI
Programa      : Ingeniería de Sistemas
Evidencia     : Fase 5 - Evaluación Final POA
Curso         : Fundamentos de programación
Código curso  : 213022B_2204
Grupo         : 213022_989
Descripción   : Gestiona el menú de un restaurante mediante una matriz de
                productos, evalúa la categoría objetivo y el umbral de precio
                base, y calcula el precio final aplicando un 15 % de
                descuento cuando se cumplen ambas condiciones. Luego permite
                registrar el pedido de un cliente y muestra la cuenta con el
                precio base, el precio final y el total a pagar.
==============================================================================
"""

# Parámetros de negocio de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 30000.0
PORCENTAJE_DESCUENTO = 0.15

# Cantidad máxima que se puede pedir de un mismo producto en cada registro
CANTIDAD_MAXIMA = 99

# Posición de cada dato en una fila de la matriz
COL_NOMBRE = 0
COL_CATEGORIA = 1
COL_PRECIO = 2

# Matriz del menú: [Nombre del producto, Categoría, Precio base en pesos]
menu_restaurante = [
    ["Bandeja paisa", "Platos fuertes", 38000.0],
    ["Churrasco con papas", "Platos fuertes", 42000.0],
    ["Pasta carbonara", "Platos fuertes", 30000.0],
    ["Sopa del día", "Platos fuertes", 18000.0],
    ["Cheesecake de maracuyá", "Postres", 32000.0],
    ["Brownie con helado", "Postres", 14000.0],
    ["Jarra de sangría", "Bebidas", 35000.0],
    ["Limonada de coco", "Bebidas", 12000.0],
]


def formatear_pesos(valor):
    """Devuelve el valor en pesos con punto como separador de miles."""
    return "$" + f"{valor:,.0f}".replace(",", ".")


def calcular_precio_final(
    categoria,
    precio_base,
    categoria_objetivo=CATEGORIA_OBJETIVO,
    umbral=UMBRAL_PRECIO,
    descuento=PORCENTAJE_DESCUENTO,
):
    """Calcula el precio final de un producto.

    Aplica el descuento solo si la categoría coincide con la categoría
    objetivo y el precio base es estrictamente mayor que el umbral.
    En cualquier otro caso mantiene el precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return round(precio_base * (1 - descuento), 2)
    return precio_base


def solicitar_entero(mensaje, minimo, maximo):
    """Pide un entero entre minimo y maximo y repite hasta que sea válido."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print(f"Dato no válido. Digite un entero de {minimo} a {maximo}.")
            continue

        if minimo <= valor <= maximo:
            return valor
        print(f"Dato fuera de rango. Digite un entero de {minimo} a {maximo}.")


def mostrar_menu(menu):
    """Imprime el menú numerado con el precio base y el precio final."""
    encabezado = (
        f"{'N°':<4}{'Producto':<24}{'Categoría':<16}"
        f"{'Precio base':>12}{'Precio final':>14}  Promoción"
    )
    print(encabezado)
    print("-" * 83)

    for i in range(len(menu)):
        nombre = menu[i][COL_NOMBRE]
        categoria = menu[i][COL_CATEGORIA]
        precio_base = menu[i][COL_PRECIO]
        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            promocion = f"{PORCENTAJE_DESCUENTO * 100:.0f} % aplicado"
        else:
            promocion = "Sin descuento"

        print(
            f"{i + 1:<4}{nombre:<24}{categoria:<16}"
            f"{formatear_pesos(precio_base):>12}"
            f"{formatear_pesos(precio_final):>14}  {promocion}"
        )

    print("-" * 83)


def tomar_pedido(menu):
    """Registra el pedido del cliente.

    Devuelve una lista con la cantidad pedida de cada producto, en la misma
    posición que la fila correspondiente de la matriz del menú.
    """
    mensaje_producto = "Número del producto (0 para terminar): "
    cantidades = [0] * len(menu)

    print("\nREGISTRO DEL PEDIDO")
    producto = solicitar_entero(mensaje_producto, 0, len(menu))
    while producto != 0:
        indice = producto - 1
        nombre = menu[indice][COL_NOMBRE]
        cantidad = solicitar_entero(
            f"Cantidad de {nombre}: ", 1, CANTIDAD_MAXIMA
        )
        cantidades[indice] += cantidad
        print(f"Agregado: {cantidad} x {nombre}")
        producto = solicitar_entero(mensaje_producto, 0, len(menu))

    return cantidades


def calcular_totales(menu, cantidades):
    """Devuelve el total sin promoción y el total con promoción."""
    total_base = 0.0
    total_final = 0.0

    for i in range(len(menu)):
        if cantidades[i] > 0:
            categoria = menu[i][COL_CATEGORIA]
            precio_base = menu[i][COL_PRECIO]
            precio_final = calcular_precio_final(categoria, precio_base)
            total_base += precio_base * cantidades[i]
            total_final += precio_final * cantidades[i]

    return total_base, total_final


def mostrar_cuenta(menu, cantidades):
    """Imprime la cuenta con el detalle de cada producto y el total."""
    print("\nCUENTA DEL PEDIDO")
    if sum(cantidades) == 0:
        print("No se registraron productos en el pedido.")
        return

    encabezado = (
        f"{'Producto':<24}{'Cant.':>6}{'Precio base':>13}"
        f"{'Precio final':>14}{'Subtotal':>13}"
    )
    print(encabezado)
    print("-" * len(encabezado))

    for i in range(len(menu)):
        cantidad = cantidades[i]
        if cantidad > 0:
            nombre = menu[i][COL_NOMBRE]
            categoria = menu[i][COL_CATEGORIA]
            precio_base = menu[i][COL_PRECIO]
            precio_final = calcular_precio_final(categoria, precio_base)
            print(
                f"{nombre:<24}{cantidad:>6}"
                f"{formatear_pesos(precio_base):>13}"
                f"{formatear_pesos(precio_final):>14}"
                f"{formatear_pesos(precio_final * cantidad):>13}"
            )

    total_base, total_final = calcular_totales(menu, cantidades)
    print("-" * len(encabezado))
    print(f"{'TOTAL DE LA CUENTA':<57}{formatear_pesos(total_final):>13}")
    print(
        f"{'Ahorro por la promoción':<57}"
        f"{formatear_pesos(total_base - total_final):>13}"
    )


def main():
    """Muestra el menú, registra el pedido y emite la cuenta."""
    print("MENÚ DEL RESTAURANTE - PROMOCIÓN")
    print(
        f"Categoría objetivo: {CATEGORIA_OBJETIVO} | "
        f"Umbral: mayor que {formatear_pesos(UMBRAL_PRECIO)} | "
        f"Descuento: {PORCENTAJE_DESCUENTO * 100:.0f} %"
    )
    print()
    mostrar_menu(menu_restaurante)

    cantidades = tomar_pedido(menu_restaurante)
    mostrar_cuenta(menu_restaurante, cantidades)


if __name__ == "__main__":
    main()