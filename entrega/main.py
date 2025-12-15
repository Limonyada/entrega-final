from colorama import init, Fore
from database import crear_tabla
from menu import mostrar_menu
from funciones import (
    registrar_producto,
    mostrar_productos,
    buscar_producto_por_id,
    actualizar_producto,
    eliminar_producto,
    reporte_stock_bajo
)

# Inicializa colorama
init(autoreset=True)

# Crea la tabla si no existe
crear_tabla()

opcion = ""

while opcion != "7":
    mostrar_menu()
    opcion = input(Fore.WHITE + "Seleccione una opción (1-7): ").strip()

    if opcion == "1":
        registrar_producto()
    elif opcion == "2":
        mostrar_productos()
    elif opcion == "3":
        buscar_producto_por_id()
    elif opcion == "4":
        actualizar_producto()
    elif opcion == "5":
        eliminar_producto()
    elif opcion == "6":
        reporte_stock_bajo()
    elif opcion == "7":
        print(Fore.MAGENTA + "Fin del programa 👋")
    else:
        print(Fore.RED + "Opción inválida.")
