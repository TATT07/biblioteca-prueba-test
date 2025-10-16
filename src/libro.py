class Libro:
    def __init__(self, isbn, titulo, autor):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

    def prestar(self):
        if not self.disponible:
            raise ValueError("El libro no está disponible")
        self.disponible = False

    def devolver(self):
        self.disponible = True

    def __repr__(self):
        return f"<Libro {self.titulo} ({self.isbn})>"
