# Python, entornos virtuales y dependencias fijadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear un entorno virtual e instalar el stack fijado a partir del lock con hashes

## Prerrequisitos

[Qué es FastAPI](../what-is-fastapi/README.es.md), Git y Python 3.12. El lock se genera para Python 3.11 o superior; este repositorio lo prueba con 3.12.

## Conceptos

Un entorno virtual es una carpeta con sus propios paquetes de Python. Separa los paquetes de esta guía de los que usan tu sistema u otros proyectos.

El archivo requirements/runtime.in dice lo que pide la guía: versiones exactas de FastAPI, Uvicorn y las otras bibliotecas de las lecciones. El archivo requirements/runtime.txt es el lock: enumera todos los paquetes instalados, incluidos los indirectos, con versión exacta y hashes SHA-256.

Con la comprobación de hashes activada, pip rechaza un archivo cuyo contenido no coincide con el lock. Recibes los mismos paquetes con los que se probó la guía, no los más nuevos del día.

## Ejemplos

Descarga el repositorio, crea el entorno y actívalo en macOS o Linux:

```bash
git clone https://github.com/RamonRDR/fastapi-study-guide.git
cd fastapi-study-guide
python3 -m venv .venv
source .venv/bin/activate
```

Los mismos pasos en Windows PowerShell:

```powershell
git clone https://github.com/RamonRDR/fastapi-study-guide.git
cd fastapi-study-guide
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Con el entorno activo, los demás comandos son iguales en todos los sistemas:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
python -c "import fastapi; print(fastapi.__version__)"
```

## Resultados esperados

La instalación termina con una línea que empieza por Successfully installed y enumera 34 paquetes. El último comando imprime 0.168.4. Mientras el entorno está activo, la mayoría de las terminales muestra (.venv) antes del prompt.

## Errores comunes

ModuleNotFoundError para fastapi: el entorno no está activo en esta terminal, así que actívalo de nuevo. PowerShell se niega a ejecutar Activate.ps1: omite la activación y llama a .venv/Scripts/python.exe directamente en lugar de python. Un error sobre hashes: no quites la opción; comprueba que usas el lock de este repositorio. No matching distribution: quizá no exista un paquete listo para tu versión de Python o plataforma, así que comprueba que python --version muestra 3.12.

## Seguridad

Los hashes protegen contra un archivo cambiado después de crear el lock. No demuestran que un paquete esté libre de errores o de código malicioso, así que instala solo aquello en lo que decidiste confiar. La carpeta .venv queda fuera de Git.

## Actividad guiada

Activa el entorno y ejecuta python -m pip list. Busca FastAPI, Starlette y Pydantic y compara sus versiones con requirements/runtime.txt. ¿Cuáles dos de los tres no aparecen en requirements/runtime.in y por qué se instalan de todos modos?

## Resumen

Crea un entorno virtual, actívalo e instala el lock con comprobación de hashes para trabajar con las mismas versiones que la guía.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Qué es FastAPI](../what-is-fastapi/README.es.md) · [Siguiente: ASGI y el servidor Uvicorn](../asgi-and-uvicorn/README.es.md)
