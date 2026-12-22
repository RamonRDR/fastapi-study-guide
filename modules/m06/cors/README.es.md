# Configuración de CORS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Configurar CORSMiddleware con orígenes, métodos y headers explícitos

## Prerrequisitos

[API keys y headers de seguridad](../api-keys-and-security-headers/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un navegador no deja que la página de un origen lea las respuestas de otro. Un origen es el esquema, el host y el puerto juntos. CORS es la forma en que el servidor dice qué otros orígenes pueden leer.

Antes de una solicitud que no es simple, como un PUT o una con `Authorization`, el navegador envía un preflight: un OPTIONS que pregunta si el origen, el método y los headers se aceptan. `CORSMiddleware` responde.

Enumera exactamente los orígenes, métodos y headers que usa tu página. `max_age` dice durante cuántos segundos el navegador puede recordar el preflight.

## Ejemplos

La página de este ejemplo estaría en `http://127.0.0.1:5500`. Los comandos imitan lo que envía el navegador:

El ejemplo es el archivo `inventory-service/steps/m06/examples/cors.py`:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CORS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["GET", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
    max_age=600,
)


@app.get("/stock")
def read_stock():
    return {"CBL-001": 120}
```

Ejecuta el ejemplo en una terminal:

```bash
python -m uvicorn cors:app --app-dir inventory-service/steps/m06/examples --host 127.0.0.1 --port 8000
```

Envía estas solicitudes desde una segunda terminal (en Windows, escribe curl.exe en lugar de curl):

```bash
curl -i http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500"
curl -i http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:9999"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500" -H "Access-Control-Request-Method: PUT"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:9999" -H "Access-Control-Request-Method: PUT"
curl -i -X OPTIONS http://127.0.0.1:8000/stock -H "Origin: http://127.0.0.1:5500" -H "Access-Control-Request-Method: DELETE"
```

## Resultados esperados

Estos son el estado, el media type y el cuerpo de cada respuesta, en el mismo orden:

```text
200 application/json
access-control-allow-origin: http://127.0.0.1:5500
vary: Origin
{"CBL-001":120}

200 application/json
{"CBL-001":120}

200 text/plain
access-control-allow-origin: http://127.0.0.1:5500
access-control-allow-methods: GET, PUT
access-control-max-age: 600
OK

400 text/plain
Disallowed CORS origin

400 text/plain
Disallowed CORS method
```

El origen conocido recibió `access-control-allow-origin`. El otro también recibió los datos, pero sin ese header, y un navegador no los entregaría a la página. Los tres preflights muestran una solicitud aceptada, un origen desconocido y un método que no está en la lista.

## Errores comunes

Usar `*` para terminar rápido: abre la lectura a cualquier página. Junto con `allow_credentials=True` es peligroso: el middleware acepta el origen de quien lo pide, así que cualquier página puede leer respuestas privadas con las cookies de la persona. Escribir el origen con una barra al final o sin el puerto: no coincide. Un error 500 que aparece como error de CORS: mira primero el log del servidor.

## Seguridad

CORS protege al usuario de un navegador y no protege la API: curl y otros programas lo ignoran. La autenticación sigue siendo necesaria en toda ruta.

## Actividad guiada

Trabaja en el archivo `inventory-service/steps/m06/start/main.py`. Ejecútalo con este comando y reinícialo después de cada cambio:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m06/start --host 127.0.0.1 --port 8000
```

Añade `CORSMiddleware` con el origen `http://127.0.0.1:5500`, los métodos GET y PUT, y los headers `Authorization` y `Content-Type`. Añádelo al final, para que sea la capa más externa. Prueba un preflight para PUT con un comando tuyo.

## Resumen

CORS enumera quién puede leer en el navegador; no es control de acceso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: API keys y headers de seguridad](../api-keys-and-security-headers/README.es.md) · [Siguiente: Secretos, límites de tasa y hardening](../secrets-and-hardening/README.es.md)
