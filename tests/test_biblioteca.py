import pytest
from src.biblioteca import Biblioteca
from src.libro import Libro
from src.usuario import Usuario

def test_flujo_completo_prestamo_devolucion(biblioteca):
    b = biblioteca
    libro = Libro(isbn="200", titulo="Python 101", autor="Guido")
    usuario = Usuario(id=10, nombre="Carlos")
    b.agregar_libro(libro)
    b.agregar_usuario(usuario)
    prestamo = b.prestar_libro(isbn="200", user_id=10)
    assert prestamo.id in b.prestamos
    assert not b.obtener_libro("200").disponible
    b.devolver_libro(prestamo.id)
    assert b.obtener_libro("200").disponible
    assert "200" not in b.obtener_usuario(10).libros_prestados

def test_agregar_libro_existente_lanza_error(biblioteca):
    b = biblioteca
    libro = Libro(isbn="201", titulo="T1", autor="A")
    b.agregar_libro(libro)
    with pytest.raises(ValueError):
        b.agregar_libro(libro)

def test_eliminar_libro_no_encontrado_lanza_keyerror(biblioteca):
    with pytest.raises(KeyError):
        biblioteca.eliminar_libro("zzz")

def test_prestar_libro_no_existe_lanza_keyerror(biblioteca):
    b = biblioteca
    b.agregar_usuario(Usuario(id=5, nombre="Dora"))
    with pytest.raises(KeyError):
        b.prestar_libro(isbn="noex", user_id=5)

def test_prestar_usuario_no_existe_lanza_keyerror(biblioteca):
    b = biblioteca
    b.agregar_libro(Libro(isbn="300", titulo="T2", autor="B"))
    with pytest.raises(KeyError):
        b.prestar_libro(isbn="300", user_id=999)
