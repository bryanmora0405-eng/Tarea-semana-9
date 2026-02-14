from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    def añadir_producto(self, producto):
        if any(p.id == producto.id for p in self.productos):
            print("Error: ID ya existe.")
            return
        self.productos.append(producto)
        print("Producto registrado.")

    def eliminar_producto(self, id_p):
        self.productos = [p for p in self.productos if p.id != id_p]

    def actualizar_producto(self, id_p, cant=None, prec=None):
        for p in self.productos:
            if p.id == id_p:
                if cant is not None: p.cantidad = cant
                if prec is not None: p.precio = prec
                return True
        return False

    def buscar_producto(self, nombre):
        # El return es clave para que main.py reciba la lista
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def mostrar_inventario(self):
        for p in self.productos: print(p)