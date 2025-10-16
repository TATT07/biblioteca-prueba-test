import pytest
from src.usuario import Usuario

def test_usuario_puede_prestar_por_defecto(usuario_ejemplo):
    assert usuario_ejemplo.puede_prestar()

def test_agregar_y_quitar_prestamo(usuario_ejemplo):
    u = usuario_ejemplo
    u.agregar_prestamo("111")
    assert "111" in u.libros_prestados
    u.quitar_prestamo("111")
    assert "111" not in u.libros_prestados

def test_agregar_mismo_isbn_lanza_error(usuario_ejemplo):
    u = usuario_ejemplo
    u.agregar_prestamo("111")
    with pytest.raises(ValueError):
        u.agregar_prestamo("111")

def test_quitar_no_tiene_lanza_error(usuario_ejemplo):
    u = usuario_ejemplo
    with pytest.raises(ValueError):
        u.quitar_prestamo("999")

def test_limite_de_prestamos():
    u = Usuario(id=2, nombre="Beto")
    u.libros_prestados = ["a", "b", "c"]
    assert not u.puede_prestar()
