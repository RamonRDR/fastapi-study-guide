# Sprint 09 · Pruebas de aplicaciones FastAPI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M07 (21 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m07`: `examples` con el código mostrado en cada lección, `start` para quien estudia y `solution` de referencia. httpx2, que exige el `TestClient` instalado, y pytest son las únicas dependencias directas nuevas. Los validadores y las pruebas unitarias de este repositorio siguen usando solo la biblioteca estándar. `start/main.py` tiene un error plantado a propósito, corregido en `solution`. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 42 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` ejecuta cada comando de prueba publicado y compara la salida y el código de salida. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan. Este módulo tiene comandos de prueba en lugar de comandos de servidor y solicitudes. El tiempo y la alineación que imprime pytest no se comparan.

## Criterios de aceptación

- [ ] AC-09.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [ ] AC-09.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-09.03 · Exactamente siete lecciones del M07, 21 archivos localizados
- [ ] AC-09.04 · Estructura controlada de lección y navegación validadas
- [ ] AC-09.05 · 106 IDs, rutas y dependencias preservados; 42 entradas planificadas
- [ ] AC-09.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [ ] AC-09.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [ ] AC-09.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [ ] AC-09.09 · Pruebas negativas del smoke, del parser y de la publicación
- [ ] AC-09.10 · Checks obligatorios aprobados con logs reales
- [ ] AC-09.11 · Codex Review en el HEAD exacto y auditoría separada
- [ ] AC-09.12 · Squash autorizado y cierre posterior al merge
