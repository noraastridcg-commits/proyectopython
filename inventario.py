class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        # Validaciones explícitas
        if nombre is None or not isinstance(nombre, str) or nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        if precio is None or not isinstance(precio, (int, float)):
            raise TypeError("El precio debe ser numérico.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if cantidad is None or not isinstance(cantidad, int):
            raise TypeError("La cantidad debe ser un número entero.")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        self.nombre = nombre.strip()
        self.precio = float(precio)
        self.cantidad = cantidad

    def actualizar_precio(self, nuevo_precio: float):
        if not isinstance(nuevo_precio, (int, float)):
            raise TypeError("El precio debe ser numérico.")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.precio = float(nuevo_precio)

    def actualizar_cantidad(self, nueva_cantidad: int):
        if not isinstance(nueva_cantidad, int):
            raise TypeError("La cantidad debe ser un entero.")
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self.cantidad = nueva_cantidad

    def calcular_valor_total(self):
        return self.precio * self.cantidad

    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Cantidad: {self.cantidad} | Total: ${self.calcular_valor_total():.2f}"


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto: Producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")
        self.productos.append(producto)

    def buscar_producto(self, nombre: str):
        if not isinstance(nombre, str) or nombre.strip() == "":
            raise ValueError("Debe ingresar un nombre válido para buscar.")

        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto

        # Manejo explícito del caso no encontrado
        raise LookupError("Producto no encontrado en el inventario.")

    def calcular_valor_inventario(self):
        return sum(p.calcular_valor_total() for p in self.productos)

    def listar_productos(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            print("\n--- LISTA DE PRODUCTOS ---")
            for producto in self.productos:
                print(producto)


def menu_principal(inventario: Inventario):
    while True:
        print("\n===== MENÚ INVENTARIO =====")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                nombre = input("Ingrese el nombre del producto: ")
                precio = float(input("Ingrese el precio: "))
                cantidad = int(input("Ingrese la cantidad: "))

                producto = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(producto)
                print("Producto agregado correctamente.")

            elif opcion == "2":
                nombre = input("Ingrese el nombre del producto a buscar: ")
                producto = inventario.buscar_producto(nombre)
                print(producto)

            elif opcion == "3":
                inventario.listar_productos()

            elif opcion == "4":
                total = inventario.calcular_valor_inventario()
                print(f"Valor total del inventario: ${total:.2f}")

            elif opcion == "5":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción no válida. Intente nuevamente.")

        except ValueError as ve:
            print(f"Error de valor: {ve}")
        except TypeError as te:
            print(f"Error de tipo: {te}")
        except LookupError as le:
            print(f"Error: {le}")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")


if __name__ == "__main__":
    inventario = Inventario()
    menu_principal(inventario)
