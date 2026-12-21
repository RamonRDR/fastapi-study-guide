# ASGI y el servidor Uvicorn

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir la interfaz ASGI y ejecutar una aplicación con uvicorn en 127.0.0.1

## Prerrequisitos

[Python, entornos virtuales y dependencias fijadas](../python-environment/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

ASGI es el acuerdo entre un servidor web de Python y una aplicación web de Python. El servidor habla HTTP en la red; la aplicación es algo que el servidor puede llamar con tres argumentos: scope, receive y send.

El scope describe la solicitud, como su tipo, método y path. La aplicación usa await en receive para obtener el cuerpo de la solicitud y await en send para entregar la respuesta por partes: primero el estado y los headers, después el cuerpo.

Uvicorn es un servidor ASGI. Le dices dónde está la aplicación con módulo:variable, así que main:app significa la variable app en el archivo main.py. Un objeto FastAPI también es una aplicación ASGI, y por eso Uvicorn puede ejecutarlo.

## Ejemplos

Rara vez escribirás ASGI a mano, pero una aplicación mínima muestra el acuerdo. Está en el archivo asgi_hello.py de la carpeta de solución del M00:

```python
async def app(scope, receive, send):
    if scope["type"] != "http":
        return
    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [(b"content-type", b"text/plain")],
    })
    await send({"type": "http.response.body", "body": b"Hello from ASGI"})
```

Ejecútala en una terminal:

```bash
python -m uvicorn asgi_hello:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Envía una solicitud desde una segunda terminal (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8000/
```

## Resultados esperados

Uvicorn imprime líneas como estas, con otro número de proceso, y sigue en ejecución:

```text
INFO:     Started server process [4242]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

El comando curl imprime la línea de estado HTTP/1.1 200 OK, algunos headers y el texto Hello from ASGI. Pulsa Ctrl+C en la primera terminal para detener el servidor.

## Errores comunes

Error loading ASGI app: el nombre del módulo o de la variable está mal, o --app-dir apunta a otra carpeta. Address already in use: otro programa ocupa el puerto 8000, así que detenlo o usa otro puerto en el comando y en la URL. Ejecutar main.py solo con python y no ver nada: el archivo solo define la aplicación, y un servidor tiene que ejecutarla.

## Seguridad

Mantén --host 127.0.0.1. La dirección 0.0.0.0 hace que el servidor acepte conexiones de otras máquinas de tu red, y estos ejemplos no tienen protección para eso.

## Actividad guiada

Cambia el cuerpo en asgi_hello.py por un texto tuyo, reinicia el servidor y repite la solicitud. Después cambia el estado a 404 y observa que el texto sigue llegando. Al final, deshaz los cambios.

## Resumen

ASGI define cómo un servidor llama a una aplicación; Uvicorn es el servidor, y módulo:variable le dice qué aplicación ejecutar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Python, entornos virtuales y dependencias fijadas](../python-environment/README.es.md) · [Siguiente: Tu primera aplicación FastAPI](../first-application/README.es.md)
