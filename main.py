from modelos.producto import Producto
from servicios.inventario import Inventario

def menu():
    inv = Inventario()
    while True:
        print("\n1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Listar | 6. Salir")
        op = input("Seleccione: ")

        if op == "1":
            id_p = input("ID: "); nom = input("Nombre: ")
            cant = int(input("Cant: ")); prec = float(input("Precio: "))
            inv.añadir_producto(Producto(id_p, nom, cant, prec))
        
        elif op == "4":
            busqueda = input("Nombre a buscar: ")
            res = inv.buscar_producto(busqueda)
            if res:
                for p in res: print(p)
            else:
                print("No se encontraron resultados.")
        
        elif op == "5":
            inv.mostrar_inventario()
            
        elif op == "6": break

if __name__ == "__main__":
    menu()