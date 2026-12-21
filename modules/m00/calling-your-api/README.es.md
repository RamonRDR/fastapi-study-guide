# Llamar a tu API con curl y Python

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar solicitudes al servicio local con curl y urllib y leer estado, headers y cuerpo

## Prerrequisitos

[Recarga automática, logs y depuración](../reload-and-debugging/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

Un cliente es cualquier programa que envía solicitudes HTTP. En esta lección usas dos: curl, para comprobaciones rápidas en la terminal, y urllib, de la biblioteca estándar de Python, para scripts.

Lee siempre tres cosas: el estado dice qué pasó, el header Content-Type dice cómo interpretar el cuerpo, y el cuerpo trae los datos o el error.

Los dos clientes tratan los errores de forma distinta. Para curl, un 404 es una respuesta normal y el comando termina con éxito. En urllib, un estado 4xx o 5xx lanza HTTPError, y ese objeto también funciona como la respuesta, con estado, headers y cuerpo.

## Ejemplos

Inicia el Inventory Service actual en una terminal:

```bash
python inventory-service/app/main.py --port 8000
```

En una segunda terminal, envía tres solicitudes. La opción -i muestra el estado y los headers:

```bash
curl http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

En Windows, escribe curl.exe, porque en algunas versiones de PowerShell curl es otro comando:

```powershell
curl.exe -i http://127.0.0.1:8000/products/CBL-001
```

El cliente de Python está en el archivo call_service.py de la carpeta de solución del M00. Ignora los proxies, porque el servicio está en tu propia computadora:

```python
import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def show(path):
    try:
        response = opener.open(BASE + path, timeout=10)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        body = json.load(response)
        print(response.status, response.headers["Content-Type"])
        print(body)


show("/products/CBL-001")
show("/products/ZZZ-999")
```

```bash
python inventory-service/steps/m00/solution/call_service.py
```

## Resultados esperados

Los tres cuerpos de curl son las líneas siguientes. La segunda respuesta tiene el estado 200; la tercera tiene el estado 404 y el tipo application/problem+json:

```text
{"status":"ok","serviceVersion":"0.1.0"}
{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}
{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has this SKU."}
```

El cliente de Python imprime diccionarios, no texto JSON:

```text
200 application/json
{'id': 1, 'sku': 'CBL-001', 'name': 'USB-C cable 1 m', 'category': 'cables', 'priceCents': 1290, 'quantity': 120}
404 application/problem+json
{'type': 'about:blank', 'title': 'Not Found', 'status': 404, 'detail': 'No product has this SKU.'}
```

## Errores comunes

Connection refused: el servicio no está en ejecución o usa otro puerto. Comprobar solo que hay un cuerpo: los errores también tienen cuerpo, así que mira primero el estado. Un HTTPError sin tratar en Python: trátalo como en el ejemplo. Suponer que todos los errores tienen el mismo formato: aquí el servicio usa un formato propio, distinto del campo detail que viste en tu primera aplicación.

## Seguridad

Estas solicitudes solo leen datos ficticios. Al llamar a una API real, define un timeout, como en el ejemplo, y nunca escribas tokens ni contraseñas en el código o en la URL.

## Actividad guiada

Pide /products/abc con curl -i y compara el estado con el de ZZZ-999. Un SKU tiene un formato válido y no existe; el otro ni siquiera es un SKU. Después añade el mismo path al cliente de Python y ejecútalo de nuevo.

## Resumen

Lee el estado, después el content type, después el cuerpo, y recuerda que curl muestra un error HTTP, mientras que urllib lo lanza como excepción.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Recarga automática, logs y depuración](../reload-and-debugging/README.es.md)
