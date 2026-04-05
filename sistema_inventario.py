class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self.nombre = nombre.strip()
        self.precio = float(precio)
        self.cantidad = int(cantidad)

    def actualizar_precio(self, nuevo_precio):
        if not isinstance(nuevo_precio, (int, float)):
            raise TypeError("El precio debe ser un número.")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.precio = float(nuevo_precio)

    def actualizar_cantidad(self, nueva_cantidad):
        if not isinstance(nueva_cantidad, int):
            raise TypeError("La cantidad debe ser un entero.")
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self.cantidad = nueva_cantidad

    def calcular_valor_total(self):
        return self.precio * self.cantidad

    def __str__(self):
        return (
            f"Producto: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Cantidad: {self.cantidad} | "
            f"Valor total: ${self.calcular_valor_total():.2f}"
        )


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")
        self.productos.append(producto)
        print(f"✔ Producto '{producto.nombre}' agregado exitosamente.")

    def buscar_producto(self, nombre):
        nombre_lower = nombre.strip().lower()
        for producto in self.productos:
            if producto.nombre.lower() == nombre_lower:
                return producto
        return None

    def calcular_valor_inventario(self):
        return sum(p.calcular_valor_total() for p in self.productos)

    def listar_productos(self):
        if not self.productos:
            print("El inventario está vacío.")
            return
        print("\n" + "=" * 55)
        print(f"{'INVENTARIO':^55}")
        print("=" * 55)
        for i, p in enumerate(self.productos, 1):
            print(f"  {i}. {p}")
        print("=" * 55)


def menu_principal():
    inventario = Inventario()
    while True:
        print("\n╔══════════════════════════════╗")
        print("║     SISTEMA DE INVENTARIO    ║")
        print("╠══════════════════════════════╣")
        print("║  1. Agregar producto         ║")
        print("║  2. Buscar producto          ║")
        print("║  3. Listar productos         ║")
        print("║  4. Calcular valor total     ║")
        print("║  5. Salir                    ║")
        print("╚══════════════════════════════╝")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            try:
                nombre = input("Nombre del producto: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                producto = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(producto)
            except ValueError as e:
                print(f"⚠ Error de valor: {e}")
            except TypeError as e:
                print(f"⚠ Error de tipo: {e}")

        elif opcion == "2":
            try:
                nombre = input("Nombre del producto a buscar: ")
                if not nombre.strip(): raise ValueError("El nombre no puede estar vacío.")
                resultado = inventario.buscar_producto(nombre)
                print(f"\n✔ {resultado}" if resultado else f"✘ No encontrado: '{nombre}'")
            except ValueError as e: print(f"⚠ {e}")

        elif opcion == "3": inventario.listar_productos()
        elif opcion == "4": print(f"\n💰 Valor total: ${inventario.calcular_valor_inventario():.2f}")
        elif opcion == "5": print("¡Hasta luego!"); break
        else: print("⚠ Opción no válida.")

if __name__ == "__main__":
    menu_principal()
