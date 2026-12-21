# Qué es FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué es FastAPI, cómo se apoya en Starlette y Pydantic y dónde encaja en un backend Python

## Prerrequisitos

Python básico (leer funciones, diccionarios y decoradores) y HTTP básico (método, estado y cuerpo JSON). Todavía no hay que instalar nada.

## Conceptos

FastAPI es un framework de Python para construir APIs web. Escribes funciones comunes, añades anotaciones de tipo, y FastAPI las usa para leer la solicitud, validar los datos, construir la respuesta y documentar la API.

Se apoya en dos bibliotecas. Starlette se ocupa de la parte web: rutas, solicitudes, respuestas y middleware. Pydantic se ocupa de los datos: comprueba los tipos y convierte entre JSON y objetos Python.

FastAPI no es un servidor ni un backend completo. Quien ejecuta la aplicación es un servidor ASGI, como Uvicorn. La base de datos, el login y el despliegue los eliges tú; esta guía cubre los dos primeros y deja el despliegue para su propia guía.

## Ejemplos

Esta es una aplicación completa. Por ahora, solo léela; ejecutarás una versión de ella más adelante en este módulo.

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}
```

El decorador indica qué método y qué path atiende la función. La función devuelve un diccionario, y FastAPI lo convierte en JSON.

## Resultados esperados

Una solicitud GET a /health recibe el estado 200 y el cuerpo JSON `{"status":"ok"}`. A partir del mismo código, FastAPI también genera un documento OpenAPI y páginas interactivas.

## Errores comunes

Creer que FastAPI sustituye al servidor: sin un servidor ASGI, nada escucha en un puerto. Tratar las anotaciones de tipo como simples comentarios: en FastAPI cambian el comportamiento, porque definen la validación. Decir que el framework es rápido y quedarse ahí: una consulta lenta sigue siendo lenta en cualquier framework.

## Seguridad

Esta lección solo muestra código. En el resto del módulo, todos los ejemplos escuchan en 127.0.0.1, así que solo tu computadora puede acceder a ellos.

## Actividad guiada

Haz tres columnas: Starlette, Pydantic y tu código. Coloca cada tarea en una columna: reconocer el path /health, rechazar texto donde se espera un número, decidir que el inventario no puede ser negativo.

## Resumen

FastAPI conecta tus funciones Python tipadas con HTTP, con Starlette en la capa web y Pydantic en los datos, y un servidor ASGI ejecuta el resultado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Python, entornos virtuales y dependencias fijadas](../python-environment/README.es.md)
