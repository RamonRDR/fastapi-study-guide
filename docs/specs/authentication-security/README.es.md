# Sprint 08 · Autenticación, autorización y seguridad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las nueve lecciones del M06 (27 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m06`: `examples` con el código mostrado en cada lección, `start` para quien estudia, `solution` de referencia y `requests` con los cuerpos de las solicitudes. PyJWT, pwdlib, argon2-cffi y python-multipart son las únicas dependencias directas nuevas. Los usuarios, contraseñas y API keys son ficticios; las claves de firma son aleatorias y existen solo mientras un servidor funciona. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 49 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan. Los access tokens cambian en cada inicio de sesión, así que los casos muestran la palabra TOKEN en su lugar. CORS se comprueba mediante los headers, no en un navegador real.

## Criterios de aceptación

- [x] AC-08.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [x] AC-08.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-08.03 · Exactamente nueve lecciones del M06, 27 archivos localizados
- [x] AC-08.04 · Estructura controlada de lección y navegación validadas
- [x] AC-08.05 · 106 IDs, rutas y dependencias preservados; 49 entradas planificadas
- [x] AC-08.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [x] AC-08.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [x] AC-08.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [x] AC-08.09 · Pruebas negativas del smoke, del parser y de la publicación
- [x] AC-08.10 · Checks obligatorios aprobados con logs reales
- [x] AC-08.11 · Codex Review en el HEAD exacto y auditoría separada
- [x] AC-08.12 · Squash autorizado y cierre posterior al merge

## Cierre

El PR #10 (HEAD `e086ad6`) pasó los checks obligatorios (run 51159336541, intento 1), el Codex Review del HEAD exacto sin hallazgos y la auditoría separada. Se fusionó por squash con autorización explícita como `f7797d00d8627c6cb81cc5d4e7b01c55f224f83e` (tree `d48df043951b3176d26caceee7c7ff8f151f7adb`). El CI posterior al merge pasó (run 51162244980, intento 1).
