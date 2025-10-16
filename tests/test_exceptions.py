import pytest
from src.biblioteca import Biblioteca
from src.libro import Libro
from src.usuario import Usuario

def test_prestar_libro_no_disponible(biblioteca):
    b = biblioteca
    libro = Libro(isbn="999", titulo="Limitado", autor="Test")
    usuario = Usuario(id=50, nombre="Laura")
    b.agregar_libro(libro)
    b.agregar_usuario(usuario)
    b.prestar_libro("999", 50)
    with pytest.raises(ValueError):
        b.prestar_libro("999", 50)

def test_devolver_libro_no_existe_prestamo(biblioteca):
    with pytest.raises(KeyError):
        biblioteca.devolver_libro(12345)

def test_buscar_libro_vacio(biblioteca):
    resultados = biblioteca.buscar_libro("Nada")
    assert resultados == []

def test_eliminar_usuario_inexistente(biblioteca):
    with pytest.raises(KeyError):
        biblioteca.eliminar_usuario(999)

def test_agregar_usuario_repetido(biblioteca):
    b = biblioteca
    u = Usuario(id=7, nombre="Mario")
    b.agregar_usuario(u)
    with pytest.raises(ValueError):
        b.agregar_usuario(u)
