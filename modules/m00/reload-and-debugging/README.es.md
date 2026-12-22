# Recarga automática, logs y depuración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar la recarga automática durante el desarrollo y leer los logs del servidor para encontrar una solicitud con fallo

## Prerrequisitos

[Estructura del proyecto y el Inventory Service](../project-layout/README.es.md), y tu ruta health en la carpeta start del M00.

## Conceptos

Con --reload, Uvicorn vigila los archivos Python y reinicia la aplicación cuando alguno cambia. La opción --reload-dir limita la vigilancia a una carpeta, para no recorrer el entorno virtual.

El log de acceso tiene una línea por solicitud: cliente, método, path y estado. Un estado 4xx significa que el servidor rechazó la solicitud; un estado 5xx significa que el servidor falló al atenderla.

Cuando tu código lanza una excepción inesperada, el cliente recibe 500 con un texto corto, y el traceback va a la terminal del servidor. Léelo desde abajo: la última línea dice cuál fue el error, y las líneas de arriba muestran dónde ocurrió.

## Ejemplos

Ejecuta tu aplicación de la carpeta start con recarga:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000 --reload --reload-dir inventory-service/steps/m00/start
```

Cambia el texto del estado en health, guarda y pide /health otra vez sin reiniciar. Después detén el servidor con Ctrl+C.

Ahora depura una ruta con un error intencional, del archivo buggy.py de la carpeta solution:

```python
from fastapi import FastAPI

app = FastAPI(title="Inventory Service", version="0.0.1")


@app.get("/price")
def price():
    product = {"sku": "CBL-001", "priceCents": 1290}
    return {"price": product["price"]}
```

```bash
python -m uvicorn buggy:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Haz la solicitud desde una segunda terminal (curl.exe en Windows):

```bash
curl -i http://127.0.0.1:8000/price
```

## Resultados esperados

Con la recarga, al guardar se imprime una línea que dice que hubo cambios, y la siguiente solicitud muestra el texto nuevo. La ruta con error responde 500 con el texto Internal Server Error, y la terminal del servidor muestra algo así, abreviado aquí:

```text
INFO:     127.0.0.1:50000 - "GET /price HTTP/1.1" 500 Internal Server Error
ERROR:    Exception in ASGI application
Traceback (most recent call last):
  ...
    return {"price": product["price"]}
                     ~~~~~~~^^^^^^^^^
KeyError: 'price'
```

El diccionario tiene la clave priceCents, no price. La línea de marcas debajo del código puede variar entre versiones de Python.

## Errores comunes

Buscar la causa en la salida de curl: el cliente solo recibe un texto genérico, y la causa está en la terminal del servidor. Leer solo la primera línea del traceback: empieza por la última. Nada se recarga: el archivo está fuera de --reload-dir o no se guardó. Un error de sintaxis durante la recarga: las solicitudes quedan esperando sin respuesta hasta que corriges y guardas el archivo, y entonces Uvicorn lo intenta de nuevo.

## Seguridad

Usa --reload solo durante el desarrollo. No envíes tracebacks a los clientes, porque revelan código y rutas de archivos, y no escribas contraseñas ni tokens en los logs.

## Actividad guiada

Copia buggy.py como fixed.py en la misma carpeta y corrige allí la ruta, para que devuelva el precio en centavos. Ejecuta el mismo comando con fixed:app en lugar de buggy:app, pide /price y comprueba que la línea del log ahora termina con 200 OK.

## Resumen

La recarga acorta el ciclo de edición, el log de acceso muestra qué solicitud falló, y la última línea del traceback dice por qué.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estructura del proyecto y el Inventory Service](../project-layout/README.es.md) · [Siguiente: Llamar a tu API con curl y Python](../calling-your-api/README.es.md)
