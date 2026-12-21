# Tu primera aplicación FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir y ejecutar una aplicación mínima que responde a un health check en JSON

## Prerrequisitos

[ASGI y el servidor Uvicorn](../asgi-and-uvicorn/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Una path operation une un método HTTP, un path y una función de Python. El decorador @app.get registra la función que lo sigue para solicitudes GET a un path.

Cuando la función devuelve un diccionario, FastAPI lo convierte en JSON, define el content type y responde con el estado 200. Un path que nadie registró recibe 404.

Un health check es una ruta pequeña que dice si el servicio está en marcha. Las personas y las herramientas de monitoreo la llaman antes de mirar cualquier otra cosa.

## Ejemplos

Inicia la aplicación de la carpeta start del M00, que todavía no tiene rutas:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000
```

En una segunda terminal, pide /health y mira el 404:

```bash
curl -i http://127.0.0.1:8000/health
```

Detén el servidor con Ctrl+C. Abre el main.py de la carpeta start y complétalo hasta que quede así:

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/health")
def health():
    return {"status": "ok"}
```

Inicia el servidor otra vez con el mismo comando y repite el curl. Para comparar con la referencia, ejecuta la solución:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

## Resultados esperados

Antes del cambio, la respuesta es el estado 404 con el cuerpo `{"detail":"Not Found"}`. Después, la respuesta trae estas líneas, junto con los headers date y server:

```text
HTTP/1.1 200 OK
content-length: 15
content-type: application/json

{"status":"ok"}
```

## Errores comunes

Sigue el 404 después de editar: no guardaste el archivo o no reiniciaste el servidor. 405 Method Not Allowed: el path existe, pero no para el método enviado. Un IndentationError o SyntaxError al iniciar: lee el final del mensaje, que indica el archivo y la línea. Olvidar el signo @: la función existe, pero no se registra ninguna ruta.

## Seguridad

Un health check suele estar abierto a cualquiera que alcance el servicio. Devuelve solo que funciona, nunca contraseñas, rutas de archivos ni configuración.

## Actividad guiada

En el main.py de la carpeta start, añade una segunda ruta, GET /about, que devuelva el nombre del servicio y de tu almacén ficticio. Inicia el servidor con el comando de la carpeta start, haz la solicitud con curl y comprueba el estado y el content type.

## Resumen

Crea la app, registra una función con @app.get, devuelve un diccionario, y FastAPI responde con JSON y estado 200.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: ASGI y el servidor Uvicorn](../asgi-and-uvicorn/README.es.md) · [Siguiente: Documentación interactiva: Swagger UI y ReDoc](../interactive-docs/README.es.md)
