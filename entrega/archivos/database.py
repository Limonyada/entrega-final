import sqlite3

def conectar_db():
    return sqlite3.connect("my_library.db")

def crear_tabla():
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            copies INTEGER NOT NULL,
            description TEXT
        )
    """)

    conexion.commit()
    conexion.close()

