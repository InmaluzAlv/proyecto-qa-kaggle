# Kaggle API - Automated QA Testing Framework

Este proyecto presenta un framework de pruebas automatizadas diseñado para validar la conectividad, autenticación y el rendimiento (SLA) de la API pública de Kaggle.

## 🛠️ Tecnologías y Herramientas
* **Lenguaje:** Python
* **Framework de Pruebas:** PyTest
* **Librerías:** Requests (Gestión de peticiones HTTP), Time (Mapeo de rendimiento), PyTest-HTML (Generación de reportes)

## 📊 Casos de Prueba Automatizados
1. **Validación de Autenticación (`test_api_autenticacion_y_conexion`):** Asegura que el handshake con la API sea correcto usando tokens de acceso dinámicos y valida la respuesta esperada (HTTP 200 OK).
2. **Validación de Rendimiento (`test_api_rendimiento_tiempo_respuesta`):** Mide el tiempo de respuesta extremo a extremo (End-to-End) de la API para garantizar que se mantenga por debajo del umbral crítico de 2.0 segundos (SLA).

## 📈 Resultados y Reportes
El framework genera de forma automática un reporte visual interactivo en HTML (`reporte_pruebas.html`) detallando el estado de las aserciones ejecutadas y los tiempos de respuesta.
