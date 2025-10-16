class Usuario:
    LIMITE_PRESTAMOS = 3

    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre
        self.libros_prestados = []

    def puede_prestar(self):
        return len(self.libros_prestados) < self.LIMITE_PRESTAMOS

    def agregar_prestamo(self, isbn):
        if isbn in self.libros_prestados:
            raise ValueError("El usuario ya tiene este libro prestado")
        if not self.puede_prestar():
            raise ValueError("Límite de préstamos alcanzado")
        self.libros_prestados.append(isbn)

    def quitar_prestamo(self, isbn):
        if isbn not in self.libros_prestados:
            raise ValueError("El usuario no tiene este libro prestado")
        self.libros_prestados.remove(isbn)
