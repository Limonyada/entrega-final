from archivos.database import conectar_db
from archivos.validaciones import validar_entero

def agregar_libro():
    title = input("Título: ")
    genre = input("Género: ")
    description = input("Descripción: ")

    while True:
        copies = input("Cantidad de copias: ")
        if validar_entero(copies):
            copies = int(copies)
            break
        print("Debe ingresar un número entero.")

    con = conectar_db()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO books (title, genre, copies, description)
        VALUES (?, ?, ?, ?)
    """, (title, genre, copies, description))

    con.commit()
    con.close()

    print("Libro agregado correctamente.")


def mostrar_libros():
    con = conectar_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM books")
    libros = cur.fetchall()
    con.close()

    if not libros:
        print("No hay libros registrados.")
        return

    for l in libros:
        print(f"""
ID: {l[0]}
Título: {l[1]}
Género: {l[2]}
Copias: {l[3]}
Descripción: {l[4]}
------------------------
""")
def buscar_libro_por_id():
    id_libro = input("Ingrese el ID del libro a buscar: ")

    if not validar_entero(id_libro):
        print("ID inválido.")
        return

    con = conectar_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM books WHERE id = ?", (id_libro,))
    libro = cur.fetchone()
    con.close()

    if libro:
        print(f"""
ID: {libro[0]}
Título: {libro[1]}
Género: {libro[2]}
Copias: {libro[3]}
Descripción: {libro[4]}
""")
    else:
        print("No se encontró un libro con ese ID.")

def actualizar_libro():
    id_libro = input("Ingrese el ID del libro a actualizar: ")

    if not validar_entero(id_libro):
        print("ID inválido.")
        return

    title = input("Nuevo título: ")
    genre = input("Nuevo género: ")
    description = input("Nueva descripción: ")

    while True:
        copies = input("Nueva cantidad de copias: ")
        if validar_entero(copies):
            copies = int(copies)
            break
        print("Debe ingresar un número.")

    con = conectar_db()
    cur = con.cursor()

    cur.execute("""
        UPDATE books
        SET title = ?, genre = ?, copies = ?, description = ?
        WHERE id = ?
    """, (title, genre, copies, description, id_libro))

    con.commit()
    con.close()

    print("Libro actualizado correctamente.")


def eliminar_libro():
    id_libro = input("ID del libro a eliminar: ")

    if not validar_entero(id_libro):
        print("ID inválido.")
        return

    con = conectar_db()
    cur = con.cursor()

    cur.execute("DELETE FROM books WHERE id = ?", (id_libro,))
    con.commit()
    con.close()

    print("Libro eliminado.")


def reporte_stock():
    limite = input("Mostrar libros con copias menores o iguales a: ")

    if not validar_entero(limite):
        print("Valor inválido.")
        return

    con = conectar_db()
    cur = con.cursor()

    cur.execute("SELECT * FROM books WHERE copies <= ?", (limite,))
    resultados = cur.fetchall()
    con.close()

    for r in resultados:
        print(f"{r[1]} | Copias: {r[3]}")
