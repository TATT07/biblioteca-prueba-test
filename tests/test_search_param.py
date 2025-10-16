import pytest
from src.biblioteca import Biblioteca
from src.libro import Libro

@pytest.mark.parametrize("titulo,esperado", [
    ("Python", True),
    ("Clean", True),
    ("NoExiste", False)
])
def test_buscar_libros_por_titulo(biblioteca, titulo, esperado):
    b = biblioteca
    b.agregar_libro(Libro(isbn="1", titulo="Python Avanzado", autor="Guido"))
    b.agregar_libro(Libro(isbn="2", titulo="Clean Code", autor="Robert"))
    resultados = b.buscar_libro(titulo)
    assert (len(resultados) > 0) == esperado

@pytest.mark.parametrize("autor,esperado", [
    ("Guido", True),
    ("Robert", True),
    ("Anonimo", False)
])
def test_buscar_libros_por_autor(biblioteca, autor, esperado):
    b = biblioteca
    b.agregar_libro(Libro(isbn="10", titulo="A", autor="Guido"))
    b.agregar_libro(Libro(isbn="20", titulo="B", autor="Robert"))
    resultados = b.buscar_libro(autor)
    assert (len(resultados) > 0) == esperado
