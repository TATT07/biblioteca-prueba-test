import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).parent.parent.resolve()
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from src.libro import Libro
from src.usuario import Usuario
from src.biblioteca import Biblioteca

@pytest.fixture
def libro_ejemplo():
    """Devuelve un libro listo para usar en pruebas."""
    return Libro(isbn="111", titulo="El Quijote", autor="Cervantes")

@pytest.fixture
def usuario_ejemplo():
    """Devuelve un usuario listo para usar en pruebas."""
    return Usuario(id=1, nombre="Ana")

@pytest.fixture
def biblioteca():
    """Crea una biblioteca vacía para pruebas."""
    return Biblioteca()
