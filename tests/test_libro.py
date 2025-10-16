import pytest

def test_libro_prestar_y_devolver(libro_ejemplo):
    libro = libro_ejemplo
    assert libro.disponible
    libro.prestar()
    assert not libro.disponible
    libro.devolver()
    assert libro.disponible

def test_prestar_no_disponible_levanta_error(libro_ejemplo):
    libro = libro_ejemplo
    libro.prestar()
    with pytest.raises(ValueError):
        libro.prestar()

def test_repr_contiene_titulo(libro_ejemplo):
    assert "Quijote" in repr(libro_ejemplo)

def test_devolver_siempre_deja_disponible(libro_ejemplo):
    libro = libro_ejemplo
    libro.devolver()
    assert libro.disponible

def test_isbn_unico(libro_ejemplo):
    assert libro_ejemplo.isbn == "111"
