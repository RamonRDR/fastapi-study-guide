# Documentación interactiva: Swagger UI y ReDoc

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explorar las páginas /docs y /redoc generadas y enviar una solicitud desde ellas

## Prerrequisitos

[Tu primera aplicación FastAPI](../first-application/README.es.md), un navegador y conexión a internet para las dos páginas de documentación.

## Conceptos

FastAPI lee tus rutas y tus tipos y produce un documento OpenAPI, una descripción de la API en JSON, en /openapi.json. No lo escribes a mano.

Dos páginas usan ese documento. Swagger UI, en /docs, enumera las operaciones y puede enviar solicitudes reales. ReDoc, en /redoc, es una página para leer.

Las páginas vienen de tu servidor, pero, por defecto, el navegador carga sus scripts y estilos desde redes públicas de contenido. Sin internet quedan en blanco, mientras que /openapi.json sigue funcionando.

## Ejemplos

Ejecuta la solución del M00:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution --host 127.0.0.1 --port 8000
```

Abre http://127.0.0.1:8000/docs en el navegador. Despliega GET /health, elige Try it out y después Execute. Luego abre http://127.0.0.1:8000/redoc y busca la misma operación.

También puedes comprobar las tres direcciones desde una segunda terminal (curl.exe en Windows):

```bash
curl -I http://127.0.0.1:8000/docs
curl -I http://127.0.0.1:8000/redoc
curl http://127.0.0.1:8000/openapi.json
```

## Resultados esperados

Swagger UI muestra el título Inventory Service, versión 0.0.1, y después de Execute muestra el código 200 y el cuerpo del health check. En la terminal, /docs y /redoc responden 200 con text/html, y el documento OpenAPI empieza así, abreviado aquí:

```text
{"openapi":"3.1.0","info":{"title":"Inventory Service","version":"0.0.1"},"paths":{"/health":{"get":{...}}}}
```

## Errores comunes

Página /docs en blanco: el navegador no pudo cargar los archivos externos, así que comprueba la conexión o algún bloqueador. Falta una ruta en la página: el servidor tiene el código anterior, así que reinícialo y recarga la página. Tratar Try it out como una simulación: envía una solicitud real a tu servidor.

## Seguridad

Execute ejecuta de verdad la operación, así que más adelante, con escritura, cambiará datos. Las páginas también describen tu API a quien pueda abrirlas; aquí solo puede hacerlo tu computadora.

## Actividad guiada

Detén la solución con Ctrl+C y ejecuta tu propia aplicación, de la carpeta start, con la ruta health de la lección anterior:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/start --host 127.0.0.1 --port 8000
```

Añade un docstring a la función health en el main.py de la carpeta start, reinicia este servidor y recarga /docs. ¿Dónde aparece el texto? Después búscalo en /openapi.json.

## Resumen

FastAPI genera OpenAPI a partir de tu código; /docs permite probar la API, /redoc permite leerla, y ambas páginas dependen de /openapi.json.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primera aplicación FastAPI](../first-application/README.es.md) · [Siguiente: Estructura del proyecto y el Inventory Service](../project-layout/README.es.md)
