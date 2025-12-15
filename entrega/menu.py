from colorama import Fore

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
