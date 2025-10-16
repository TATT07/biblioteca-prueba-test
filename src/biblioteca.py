from src.libro import Libro
from src.usuario import Usuario
from src.prestamo import Prestamo

class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.usuarios = {}
        self.prestamos = {}

    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            raise ValueError("El libro ya existe")
        self.libros[libro.isbn] = libro

    def eliminar_libro(self, isbn):
        if isbn not in self.libros:
            raise KeyError("El libro no existe")
        del self.libros[isbn]

    def agregar_usuario(self, usuario):
        if usuario.id in self.usuarios:
            raise ValueError("El usuario ya existe")
        self.usuarios[usuario.id] = usuario

    def eliminar_usuario(self, user_id):
        if user_id not in self.usuarios:
            raise KeyError("El usuario no existe")
        del self.usuarios[user_id]

    def obtener_libro(self, isbn):
        if isbn not in self.libros:
            raise KeyError("El libro no existe")
        return self.libros[isbn]

    def prestar_libro(self, isbn, user_id):
        if isbn not in self.libros:
            raise KeyError("El libro no existe")
        if user_id not in self.usuarios:
            raise KeyError("El usuario no existe")

        libro = self.libros[isbn]
        usuario = self.usuarios[user_id]
        if not libro.disponible:
            raise ValueError("El libro no está disponible")
        if not usuario.puede_prestar():
            raise ValueError("El usuario alcanzó el límite de préstamos")

        libro.prestar()
        usuario.agregar_prestamo(isbn)
        prestamo_id = len(self.prestamos) + 1
        prestamo = Prestamo(id=prestamo_id, libro_isbn=isbn, usuario_id=user_id)
        self.prestamos[prestamo_id] = prestamo
        return prestamo

    def devolver_libro(self, id_prestamo, id_usuario=None):
        if id_prestamo not in self.prestamos:
            raise KeyError("El préstamo no existe")
        prestamo = self.prestamos[id_prestamo]
        if id_usuario is not None and prestamo.usuario_id != id_usuario:
            raise ValueError("El préstamo no pertenece a este usuario")
        prestamo.devolver()
        libro = self.libros[prestamo.libro_isbn]
        libro.devolver()
        usuario = self.usuarios[prestamo.usuario_id]
        usuario.quitar_prestamo(prestamo.libro_isbn)
        return True

    def buscar_libro(self, termino):
        if not termino:
            raise ValueError("El término de búsqueda está vacío")
        return [l for l in self.libros.values() if termino.lower() in l.titulo.lower() or termino.lower() in l.autor.lower()]
    
    
    def obtener_usuario(self, id_usuario):
        if id_usuario not in self.usuarios:
            raise KeyError("Usuario no encontrado")
        return self.usuarios[id_usuario]
