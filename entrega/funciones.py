import sqlite3
from colorama import Fore
from database import conectar_db


def registrar_producto():
    print(Fore.CYAN + "\n--- REGISTRO DE PRODUCTO ---")

    nombre = input("Nombre: ").strip()
    descripcion = input("Descripción: ").strip()
    categoria = input("Categoría: ").strip()

    while True:
        cantidad = input("Cantidad: ").strip()
        if cantidad.isdigit():
            cantidad = int(cantidad)
            break
        print(Fore.RED + "Cantidad inválida.")

    while True:
        precio = input("Precio: ").strip()
        try:
            precio = float(precio)
            break
        except ValueError:
            print(Fore.RED + "Precio inválido.")

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))

    conexion.commit()
    conexion.close()

    print(Fore.GREEN + "✔ Producto registrado correctamente.")


def mostrar_productos():
    print(Fore.CYAN + "\n--- LISTA DE PRODUCTOS ---")

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conexion.close()

    if not productos:
        print(Fore.YELLOW + "No hay productos registrados.")
        return

    for p in productos:
        print(Fore.WHITE + "-" * 30)
        print(Fore.YELLOW + f"ID: {p[0]}")
        print(f"Nombre: {p[1]}")
        print(f"Descripción: {p[2]}")
        print(f"Cantidad: {p[3]}")
        print(f"Precio: ${p[4]}")
        print(f"Categoría: {p[5]}")


def buscar_producto_por_id():
    print(Fore.CYAN + "\n--- BÚSQUEDA POR ID ---")

    id_producto = input("Ingrese el ID: ").strip()

    if not id_producto.isdigit():
        print(Fore.RED + "ID inválido.")
        return

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
    producto = cursor.fetchone()
    conexion.close()

    if producto:
        print(Fore.GREEN + "\nProducto encontrado:")
        print(f"Nombre: {producto[1]}")
        print(f"Cantidad: {producto[3]}")
        print(f"Precio: ${producto[4]}")
        print(f"Categoría: {producto[5]}")
    else:
        print(Fore.YELLOW + "Producto no encontrado.")


def actualizar_producto():
    print(Fore.CYAN + "\n--- ACTUALIZAR PRODUCTO ---")

    id_producto = input("ID del producto: ").strip()

    if not id_producto.isdigit():
        print(Fore.RED + "ID inválido.")
        return

    nombre = input("Nuevo nombre: ").strip()
    descripcion = input("Nueva descripción: ").strip()
    categoria = input("Nueva categoría: ").strip()

    while True:
        cantidad = input("Nueva cantidad: ").strip()
        if cantidad.isdigit():
            cantidad = int(cantidad)
            break
        print(Fore.RED + "Cantidad inválida.")

    while True:
        precio = input("Nuevo precio: ").strip()
        try:
            precio = float(precio)
            break
        except ValueError:
            print(Fore.RED + "Precio inválido.")

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=?
        WHERE id=?
    """, (nombre, descripcion, cantidad, precio, categoria, id_producto))

    conexion.commit()
    conexion.close()

    print(Fore.GREEN + "✔ Producto actualizado correctamente.")


def eliminar_producto():
    print(Fore.CYAN + "\n--- ELIMINAR PRODUCTO ---")

    id_producto = input("ID del producto: ").strip()

    if not id_producto.isdigit():
        print(Fore.RED + "ID inválido.")
        return

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
    conexion.commit()
    conexion.close()

    print(Fore.GREEN + "✔ Producto eliminado correctamente.")


def reporte_stock_bajo():
    print(Fore.CYAN + "\n--- REPORTE DE STOCK BAJO ---")

    limite = input("Ingrese el límite: ").strip()

    if not limite.isdigit():
        print(Fore.RED + "Valor inválido.")
        return

    limite = int(limite)

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
    productos = cursor.fetchall()
    conexion.close()

    if not productos:
        print(Fore.YELLOW + "No hay productos con stock bajo.")
        return

    print(Fore.RED + "\nProductos con stock bajo:")
    for p in productos:
        print(f"ID {p[0]} | {p[1]} | Cantidad: {p[3]}")
