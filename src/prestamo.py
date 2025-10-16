from datetime import datetime

class Prestamo:
    def __init__(self, id, libro_isbn, usuario_id, fecha_prestamo=None):
        self.id = id
        self.libro_isbn = libro_isbn
        self.usuario_id = usuario_id
        self.fecha_prestamo = fecha_prestamo or datetime.now()
        self.fecha_devolucion = None

    def devolver(self):
        if self.fecha_devolucion is not None:
            raise ValueError("El libro ya fue devuelto")
        self.fecha_devolucion = datetime.now()

    def esta_activo(self):
        return self.fecha_devolucion is None

    def __repr__(self):
        return f"<Prestamo {self.id} - Libro: {self.libro_isbn} - Usuario: {self.usuario_id}>"
