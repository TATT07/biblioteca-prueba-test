# 📚 Sistema de Gestión de Biblioteca

Proyecto práctico integrador: sistema básico de gestión de biblioteca con **pruebas automatizadas** usando `pytest` y `pytest-cov`.

---

## 🚀 Requisitos previos

- Python 3.8 o superior  
- pip actualizado  

Instalar dependencias:

```bash
pip install pytest pytest-cov
🗂️ Estructura del proyecto
markdown
Copiar código
biblioteca/
│
├── src/
│   ├── __init__.py
│   ├── libro.py
│   ├── usuario.py
│   ├── prestamo.py
│   └── biblioteca.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_libro.py
│   ├── test_usuario.py
│   ├── test_prestamo.py
│   ├── test_biblioteca.py
│   ├── test_search_param.py
│   └── test_excepciones.py
│
├── manual_vs_automatizado.md
├── pytest.ini
└── README.md
⚙️ Ejecución de pruebas
Ejecutar todas las pruebas:

bash
Copiar código
pytest tests/ -v
Ejecutar pruebas con reporte de cobertura:

bash
Copiar código
pytest tests/ -v --cov=biblioteca --cov-report=html
Esto genera una carpeta htmlcov/ con el archivo:

bash
Copiar código
htmlcov/index.html
Abre ese archivo en tu navegador para ver la cobertura visual completa del código.

✅ Resultados de la ejecución
Total de pruebas: 31

Estado: 100% aprobadas

Cobertura: superior al 80%

Frameworks usados: pytest, pytest-cov

Ejemplo de salida del terminal:

diff
Copiar código
===================================== test session starts =====================================
collected 31 items
===================================== 31 passed in 0.07s =====================================
🎯 Objetivos del proyecto
Demostrar el cambio del testing manual al automatizado.

Alcanzar una cobertura mínima del 80% con pytest-cov.

Implementar un flujo completo de préstamo y devolución.

Probar múltiples escenarios con parametrización.

Manejar errores con excepciones controladas.

🧪 Tipos de pruebas
Tipo de prueba	Archivo correspondiente
Unitarias (Libro, Usuario, Préstamo)	test_libro.py, test_usuario.py, test_prestamo.py
Integración (flujo completo)	test_biblioteca.py
Parametrizadas (búsquedas)	test_search_param.py
Manejo de excepciones	test_excepciones.py

🧾 Entregables
Código fuente funcional (src/)

Suite completa de pruebas (tests/)

Reporte HTML de cobertura (htmlcov/)

Documento comparativo (manual_vs_automatizado.md)

Este README.md con instrucciones actualizadas

👨‍💻 Autor
Proyecto desarrollado por Lisandro Rueda Thomas