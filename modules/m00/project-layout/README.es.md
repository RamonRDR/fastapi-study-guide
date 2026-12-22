# Estructura del proyecto y el Inventory Service

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Navegar por las carpetas de punto de partida y de solución de referencia del Inventory Service

## Prerrequisitos

[Documentación interactiva: Swagger UI y ReDoc](../interactive-docs/README.es.md), con el entorno activo y la terminal en la carpeta del repositorio.

## Conceptos

El Inventory Service es el proyecto que crece con esta guía: una API para un almacén ficticio. Su carpeta tiene dos tipos de código.

La carpeta app contiene el servicio actual, con sus datos en la carpeta data. La carpeta steps contiene la práctica de cada módulo: start es donde escribes, y solution es la referencia para comparar. Cada módulo con práctica recibe su propio par de carpetas.

Trabaja en start, inténtalo por tu cuenta y abre solution solo después de tu intento. Si quieres empezar de cero, Git puede restaurar el archivo original.

## Ejemplos

Las partes que importan ahora:

```text
inventory-service/
  app/main.py
  data/inventory.json
  steps/
    m00/
      start/main.py
      solution/main.py
      solution/asgi_hello.py
      solution/buggy.py
      solution/call_service.py
```

Ejecuta el servicio actual, que tiene su propia línea de comandos y siempre escucha en 127.0.0.1:

```bash
python inventory-service/app/main.py --port 8000
```

Compruébalo desde una segunda terminal (curl.exe en Windows):

```bash
curl http://127.0.0.1:8000/health
```

## Resultados esperados

La respuesta es `{"status":"ok","serviceVersion":"0.1.0"}`. Tiene un campo más que tu aplicación del M00, porque el servicio en app va por delante del ejercicio del M00.

## Errores comunes

No such file or directory: la terminal no está en la carpeta del repositorio, así que vuelve a la carpeta que contiene inventory-service. Confundir las aplicaciones: hay un main.py en app, en start y en solution, así que comprueba cuál indica tu comando. Editar solution sin querer: usa git status para ver qué cambió.

## Seguridad

Todos los productos y nombres del conjunto de datos son ficticios. Nunca pongas datos reales de clientes ni contraseñas en un proyecto de práctica, porque pueden acabar en un repositorio público.

## Actividad guiada

Abre los tres archivos main.py y anota una cosa que app tiene y solution no. Después cambia una línea en start, ejecuta git status y git diff y usa git restore con la ruta del archivo para deshacerlo. Restaura solo lo que no quieras conservar.

## Resumen

La carpeta app es el servicio, start es tu espacio de trabajo y solution es la referencia de cada módulo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Documentación interactiva: Swagger UI y ReDoc](../interactive-docs/README.es.md) · [Siguiente: Recarga automática, logs y depuración](../reload-and-debugging/README.es.md)
