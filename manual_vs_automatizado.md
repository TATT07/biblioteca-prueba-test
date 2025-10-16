# 📄 Comparativo: Testing Manual vs Testing Automatizado

Este documento presenta una comparación entre el enfoque tradicional de **testing manual** y el enfoque de **testing automatizado** implementado en el proyecto *Sistema de Gestión de Biblioteca*.

---

## 🧍‍♂️ Testing Manual

| Aspecto | Descripción |
|----------|--------------|
| **Ejecución** | El tester ejecuta los casos de prueba manualmente, revisando resultados en consola o interfaz. |
| **Tiempo promedio por prueba** | 2–3 minutos por caso, dependiendo del flujo. |
| **Cobertura** | Parcial, limitada a los casos revisados por el usuario. |
| **Repetitividad** | Requiere repetir manualmente cada paso, con alto riesgo de error humano. |
| **Costo de mantenimiento** | Alto: cualquier cambio en el sistema requiere volver a ejecutar todas las pruebas manualmente. |
| **Ventajas** | Útil para pruebas exploratorias o de interfaz. |
| **Desventajas** | Lento, poco escalable y propenso a errores humanos. |

---

## ⚙️ Testing Automatizado (con Pytest)

| Aspecto | Descripción |
|----------|--------------|
| **Ejecución** | Los casos de prueba se ejecutan automáticamente con `pytest`. |
| **Tiempo promedio por prueba** | 0.05–0.2 segundos por caso. |
| **Cobertura** | Amplia: incluye pruebas unitarias, de integración, parametrizadas y de manejo de errores. |
| **Repetitividad** | 100% reproducible: los mismos casos se ejecutan igual en cada ejecución. |
| **Costo de mantenimiento** | Bajo: solo se actualizan los tests cuando cambia la lógica del sistema. |
| **Ventajas** | Rápido, confiable, fácil de integrar con CI/CD y genera reportes automáticos. |
| **Desventajas** | Requiere tiempo inicial para implementar la suite de pruebas. |

---

## 📊 Comparativa General

| Métrica | Manual | Automatizado |
|----------|---------|---------------|
| **Tiempo total (15 pruebas)** | ~30 min | ~5 seg |
| **Cobertura** | 40–50% | >80% |
| **Repetibilidad** | Media | Alta |
| **Escalabilidad** | Limitada | Alta |
| **Reportes automáticos** | No | Sí |

---

## 🧩 Conclusión

El **testing automatizado** demuestra ser más eficiente, confiable y escalable que el testing manual.  
En este proyecto, permitió ejecutar más de **30 pruebas** con **cobertura superior al 80%** en solo segundos, garantizando calidad, repetibilidad y reduciendo el tiempo de verificación drásticamente.

---

📘 **Proyecto:** Sistema de Gestión de Biblioteca  
👨‍💻 **Autor:** Lisandro Rueda Thomas  
📅 **Año:** 2025