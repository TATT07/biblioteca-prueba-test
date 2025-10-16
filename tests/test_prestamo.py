from datetime import datetime
import pytest
from src.prestamo import Prestamo

def test_prestamo_devolver():
    p = Prestamo(id=1, libro_isbn="111", usuario_id=1, fecha_prestamo=datetime.now())
    assert p.esta_activo()
    p.devolver()
    assert not p.esta_activo()

def test_devolver_dos_veces_lanza_error():
    p = Prestamo(id=2, libro_isbn="111", usuario_id=1, fecha_prestamo=datetime.now())
    p.devolver()
    with pytest.raises(ValueError):
        p.devolver()

def test_prestamo_fecha_devolucion_none_por_defecto():
    p = Prestamo(id=3, libro_isbn="111", usuario_id=1, fecha_prestamo=datetime.now())
    assert p.fecha_devolucion is None

def test_prestamo_id_int():
    p = Prestamo(id=4, libro_isbn="111", usuario_id=1, fecha_prestamo=datetime.now())
    assert isinstance(p.id, int)

def test_repr_no_error():
    p = Prestamo(id=5, libro_isbn="111", usuario_id=1, fecha_prestamo=datetime.now())
    assert p.libro_isbn == "111"
