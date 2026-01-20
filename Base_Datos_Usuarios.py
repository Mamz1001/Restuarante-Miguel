
class Usuario:
    def __init__(self, nombre_usuario, contrasena):
        self.nombre_usuario = nombre_usuario
        self.contrasena = contrasena  # En producción, usar hash

class BaseDeDatosUsuarios:
    def __init__(self):
        self.usuarios = []
        self.cargar_usuarios_iniciales()

    def cargar_usuarios_iniciales(self):
        self.usuarios.append(Usuario("admin", "1234"))
        self.usuarios.append(Usuario("cajero", "abcd"))

    def login(self, nombre_usuario, contrasena):
        for usuario in self.usuarios:
            if usuario.nombre_usuario == nombre_usuario and usuario.contrasena == contrasena:
                return usuario
        return None
