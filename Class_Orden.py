
class Orden:
    def __init__(self, usuario):
        self.usuario = usuario
        self.detalle = []  # Lista de tuplas (Platillo, cantidad)
        self.total = 0

    def agregar_platillo(self, platillo, cantidad):
        self.detalle.append((platillo, cantidad))
        self.total += platillo.precio * cantidad

    def generar_ticket(self):
        print("\n===== TICKET =====")
        print(f"Usuario: {self.usuario.nombre_usuario}")
        for platillo, cantidad in self.detalle:
            subtotal = platillo.precio * cantidad
            print(f"{platillo.nombre} x{cantidad} - ${platillo.precio} c/u = ${subtotal}")
        print(f"TOTAL: ${self.total}")
        print("=================\n")
