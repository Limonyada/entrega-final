import sqlite3
from colorama import init, Fore, Style

# Inicializa colorama (necesario en Windows)
init(autoreset=True)

# ---------------------------------
# CONEXIÓN Y BASE DE DATOS
# ---------------------------------

def conectar_db():
    """Conecta a la base de datos inventario.db"""
    return sqlite3.connect("inventario.db")


def crear_tabla():
    """Crea la tabla productos si no existe"""
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()
    conexion.close()


# ---------------------------------
# FUNCIONES PRINCIPALES
# ---------------------------------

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
        print(Fore.RED + "Error: debe ser un número entero.")

    while True:
        precio = input("Precio: ").strip()
        try:
            precio = float(precio)
            break
        except ValueError:
            print(Fore.RED + "Error: debe ser un número.")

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

    limite = input("Ingrese el límite de cantidad: ").strip()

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


# ---------------------------------
# MENÚ
# ---------------------------------

def mostrar_menu():
    print(Fore.BLUE + """
=================================
   SISTEMA DE INVENTARIO
=================================
1. Registrar producto
2. Mostrar productos
3. Buscar producto por ID
4. Actualizar producto
5. Eliminar producto
6. Reporte de stock bajo
7. Salir
""")


# ---------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------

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
