from archivos.database import crear_tabla
from archivos.integracion_db import (
    agregar_libro,
    mostrar_libros,
    buscar_libro_por_id,
    actualizar_libro,
    eliminar_libro,
    reporte_stock
)

crear_tabla()

opcion = ""

while opcion != "7":
    print("""
******** SISTEMA DE BIBLIOTECA ********
1. Agregar libro
2. Mostrar libros
3. Buscar libro por ID
4. Actualizar libro
5. Eliminar libro
6. Reporte de stock
7. Salir
**************************************
""")

    opcion = input("Seleccione una opción (1-7): ")

    
    if opcion == "1":
        agregar_libro()
    elif opcion == "2":
        mostrar_libros()
    elif opcion == "3":
        buscar_libro_por_id()
    elif opcion == "4":
        actualizar_libro()
    elif opcion == "5":
        eliminar_libro()
    elif opcion == "6":
        reporte_stock()
    elif opcion == "7":
        print("Saliendo del programa...")
    else:
        print("Opción inválida.")