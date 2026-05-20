import pytest
import requests
import time

def obtener_token():
    try:
        with open("token.txt", "r") as archivo:
            return archivo.read().strip()
    except FileNotFoundError:
        pytest.fail("Error Crítico de Configuración: El archivo token.txt no se encuentra en la carpeta del proyecto.")

# Caso de Prueba 1: Verificar Autenticación y Conectividad con la API
def test_api_autenticacion_y_conexion():
    token = obtener_token()
    url = "https://www.kaggle.com/api/v1/datasets/list"
    
    # Configuramos las credenciales en la cabecera de la petición (Headers)
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    print("\n[QA INFO] Iniciando prueba de conexión con la API de Kaggle...")
    respuesta = requests.get(url, headers=headers)
    
    # Aserción 1: Validar que el código de estado HTTP sea 200 (OK)
    assert respuesta.status_code == 200, f"Error de Autenticación: Se esperaba 200 pero se obtuvo {respuesta.status_code}"
    print("[QA PASS] Autenticación exitosa. La API responde correctamente.")

# Caso de Prueba 2: Validar Rendimiento (Tiempo de Respuesta)
def test_api_rendimiento_tiempo_respuesta():
    token = obtener_token()
    url = "https://www.kaggle.com/api/v1/datasets/list"
    headers = {"Authorization": f"Bearer {token}"}
    
    limite_aceptable_segundos = 2.0
    
    # Medimos el tiempo que tarda la API en responder
    tiempo_inicio = time.time()
    respuesta = requests.get(url, headers=headers)
    tiempo_fin = time.time()
    
    tiempo_total = tiempo_fin - tiempo_inicio
    print(f"\n[QA INFO] Tiempo de respuesta medido: {tiempo_total:.2f} segundos.")
    
    # Aserción 2: Validar que el rendimiento esté dentro del SLA (menos de 2 segundos)
    assert tiempo_total < limite_aceptable_segundos, f"Alerta de Rendimiento: La API tardó demasiado ({tiempo_total:.2f}s)"
    print(f"[QA PASS] Rendimiento óptimo. Tiempo inferior al límite de {limite_aceptable_segundos}s.")
