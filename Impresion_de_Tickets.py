import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QListWidget, QMessageBox,
    QComboBox, QSpinBox, QInputDialog, QFrame, QDialog,
    QScrollArea
)
from PyQt5.QtCore import Qt

from Base_Datos_Usuarios import BaseDeDatosUsuarios
from Base_Datos_Platillos import BaseDeDatosPlatillos
from Class_Orden import Orden

# ---------- LOGIN ----------
class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🍽 Restaurante Miguel - Login")
        self.setFixedSize(400, 300)
        self.setStyleSheet("background:#f5f6fa;")

        self.db_usuarios = BaseDeDatosUsuarios()

        titulo = QLabel("INICIAR SESIÓN")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
            color:#2c3e50;
            margin-bottom:20px;
        """)

        self.usuario = QLineEdit()
        self.usuario.setPlaceholderText("Usuario")
        self.usuario.setStyleSheet(self.input_style())

        self.contra = QLineEdit()
        self.contra.setPlaceholderText("Contraseña")
        self.contra.setEchoMode(QLineEdit.Password)
        self.contra.setStyleSheet(self.input_style())

        btn = QPushButton("Entrar")
        btn.setStyleSheet(self.button_style("#27ae60"))
        btn.clicked.connect(self.login)

        # Frame central
        frame = QFrame()
        frame.setStyleSheet("""
            background:white;
            border-radius:15px;
            padding:20px;
        """)
        layout_frame = QVBoxLayout()
        layout_frame.addWidget(titulo)
        layout_frame.addWidget(self.usuario)
        layout_frame.addWidget(self.contra)
        layout_frame.addWidget(btn)
        frame.setLayout(layout_frame)

        main_layout = QVBoxLayout()
        main_layout.addStretch()
        main_layout.addWidget(frame)
        main_layout.addStretch()
        self.setLayout(main_layout)

    def input_style(self):
        return """
            padding:8px;
            font-size:14px;
            border:1px solid #bdc3c7;
            border-radius:5px;
        """

    def button_style(self, color):
        return f"""
            background:{color};
            color:white;
            font-weight:bold;
            padding:10px;
            border:none;
            border-radius:8px;
            font-size:14px;
        """

    def login(self):
        usuario = self.db_usuarios.login(self.usuario.text(), self.contra.text())
        if usuario:
            self.menu = MenuWindow(usuario)
            self.menu.show()
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Usuario o contraseña incorrectos")


# ---------- TICKET ----------
class TicketDialog(QDialog):
    def __init__(self, usuario, orden):
        super().__init__()
        self.setWindowTitle("🎫 Ticket de Compra")
        self.setFixedSize(400, 500)
        self.setStyleSheet("background:#ecf0f1;")

        layout = QVBoxLayout()

        # Título
        titulo = QLabel("🍽 Restaurante Miguel")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size:20px; font-weight:bold; color:#2c3e50;")
        layout.addWidget(titulo)

        subtitulo = QLabel(f"Usuario: {usuario.nombre_usuario}")
        subtitulo.setAlignment(Qt.AlignCenter)
        subtitulo.setStyleSheet("font-size:14px; color:#34495e; margin-bottom:15px;")
        layout.addWidget(subtitulo)

        # Área scrollable
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)

        # Detalle de productos
        for p, c in orden.detalle:
            lbl = QLabel(f"{p.nombre}  x{c}  ${p.precio * c}")
            lbl.setStyleSheet("font-size:14px; margin:3px;")
            scroll_layout.addWidget(lbl)

        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

        # Total
        total_lbl = QLabel(f"TOTAL: ${orden.total}")
        total_lbl.setAlignment(Qt.AlignRight)
        total_lbl.setStyleSheet("""
            font-size:18px;
            font-weight:bold;
            color:#e67e22;
            margin-top:15px;
            margin-right:10px;
        """)
        layout.addWidget(total_lbl)

        # Pie del ticket
        pie = QLabel("Gracias por su compra!\n¡Vuelva pronto! 🍴")
        pie.setAlignment(Qt.AlignCenter)
        pie.setStyleSheet("font-size:12px; color:#7f8c8d; margin-top:20px;")
        layout.addWidget(pie)

        self.setLayout(layout)


# ---------- MENU ----------
class MenuWindow(QWidget):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.setWindowTitle(f"🍽 Restaurante Miguel - {usuario.nombre_usuario}")
        self.setFixedSize(700, 550)
        self.setStyleSheet("background:#ecf0f1;")

        self.db_platillos = BaseDeDatosPlatillos()
        self.orden = Orden(usuario)

        self.es_admin = usuario.nombre_usuario == "admin"

        titulo = QLabel("MENÚ DEL RESTAURANTE")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size:24px; font-weight:bold; color:#34495e; margin-bottom:15px;")

        # Categoría
        self.combo = QComboBox()
        self.combo.addItems(["Comida", "Entrada", "Postre", "Bebida"])
        self.combo.currentTextChanged.connect(self.cargar_platillos)
        self.combo.setStyleSheet("""
            padding:5px;
            font-size:14px;
            border:1px solid #bdc3c7;
            border-radius:5px;
        """)

        self.lista = QListWidget()
        self.lista.setStyleSheet("""
            font-size:14px;
            border:1px solid #bdc3c7;
            border-radius:5px;
            padding:5px;
        """)

        self.cantidad = QSpinBox()
        self.cantidad.setMinimum(1)
        self.cantidad.setStyleSheet("padding:5px; font-size:14px;")

        btn_agregar = QPushButton("Agregar a la orden")
        btn_agregar.setStyleSheet(self.button_style("#3498db"))
        btn_agregar.clicked.connect(self.agregar_platillo)

        btn_finalizar = QPushButton("Finalizar pedido")
        btn_finalizar.setStyleSheet(self.button_style("#e67e22"))
        btn_finalizar.clicked.connect(self.finalizar)

        self.btn_nuevo = QPushButton("➕ Agregar Platillo")
        self.btn_nuevo.setStyleSheet(self.button_style("#9b59b6"))
        self.btn_nuevo.clicked.connect(self.agregar_platillo_admin)
        self.btn_nuevo.setVisible(self.es_admin)

        layout = QVBoxLayout()
        layout.addWidget(titulo)
        layout.addWidget(QLabel("Categoría:"))
        layout.addWidget(self.combo)
        layout.addWidget(self.lista)

        h = QHBoxLayout()
        h.addWidget(QLabel("Cantidad:"))
        h.addWidget(self.cantidad)
        h.addWidget(btn_agregar)
        layout.addLayout(h)

        layout.addWidget(self.btn_nuevo)
        layout.addWidget(btn_finalizar)
        layout.addStretch()
        self.setLayout(layout)
        self.cargar_platillos("Comida")

    def button_style(self, color):
        return f"""
            background:{color};
            color:white;
            font-weight:bold;
            padding:8px;
            border:none;
            border-radius:8px;
            font-size:14px;
        """

    def cargar_platillos(self, categoria):
        self.lista.clear()
        for p in self.db_platillos.platillos:
            if p.categoria == categoria:
                self.lista.addItem(f"{p.id} - {p.nombre} (${p.precio})")

    def agregar_platillo(self):
        item = self.lista.currentItem()
        if not item:
            QMessageBox.warning(self, "Error", "Seleccione un platillo")
            return
        id_p = int(item.text().split(" - ")[0])
        platillo = next(p for p in self.db_platillos.platillos if p.id == id_p)
        self.orden.agregar_platillo(platillo, self.cantidad.value())
        QMessageBox.information(self, "Agregado", "Platillo agregado a la orden")

    def agregar_platillo_admin(self):
        nombre, ok = QInputDialog.getText(self, "Nuevo platillo", "Nombre:")
        if not ok or not nombre:
            return
        precio, ok = QInputDialog.getInt(self, "Nuevo platillo", "Precio:")
        if not ok:
            return
        categoria = self.combo.currentText()
        self.db_platillos.agregar_platillo(nombre, precio, categoria)
        self.cargar_platillos(categoria)
        QMessageBox.information(self, "Éxito", "Platillo agregado correctamente")

    def finalizar(self):
        if not self.orden.detalle:
            QMessageBox.warning(self, "Error", "No hay platillos en la orden")
            return
        dialog = TicketDialog(self.usuario, self.orden)
        dialog.exec_()
        # Reiniciar la orden
        self.orden.detalle.clear()
        self.orden.total = 0


# ---------- MAIN ----------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    login = LoginWindow()
    login.show()
    sys.exit(app.exec_())
