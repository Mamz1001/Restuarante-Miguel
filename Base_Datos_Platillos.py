import json
import os

class Platillo:
    def __init__(self, id_platillo, nombre, precio, categoria):
        self.id = id_platillo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria
        }


class BaseDeDatosPlatillos:
    ARCHIVO = "data/platillos.json"

    def __init__(self):
        self.platillos = []
        self.cargar()

    def cargar(self):
        os.makedirs("data", exist_ok=True)

        if os.path.exists(self.ARCHIVO):
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                try:
                    datos = json.load(f)
                except json.JSONDecodeError:
                    datos = []

            if not datos:
                self.cargar_platillos_iniciales()
                self.guardar()
            else:
                for p in datos:
                    self.platillos.append(
                        Platillo(p["id"], p["nombre"], p["precio"], p["categoria"])
                    )
        else:
            self.cargar_platillos_iniciales()
            self.guardar()


    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            json.dump([p.to_dict() for p in self.platillos], f, indent=4)

    def cargar_platillos_iniciales(self):
        self.platillos = [
            Platillo(1, "Hamburguesa", 80, "Comida"),
            Platillo(2, "Pizza", 120, "Comida"),
            Platillo(3, "Hot Dog", 50, "Comida"),
            Platillo(4, "Tacos", 70, "Comida"),
            Platillo(5, "Sandwich", 55, "Comida"),
            Platillo(6, "Papas", 40, "Entrada"),
            Platillo(7, "Ensalada", 60, "Entrada"),
            Platillo(8, "Helado", 35, "Postre"),
            Platillo(9, "Refresco", 25, "Bebida"),
            Platillo(10, "Café", 30, "Bebida")
        ]

    def agregar_platillo(self, nombre, precio, categoria):
        nuevo_id = max(p.id for p in self.platillos) + 1
        self.platillos.append(Platillo(nuevo_id, nombre, precio, categoria))
        self.guardar()
