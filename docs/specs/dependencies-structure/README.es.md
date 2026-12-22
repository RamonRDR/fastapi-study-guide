# Sprint 05 · Dependencias y estructura de la aplicación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: las siete lecciones del M03 (21 documentos Markdown), publicadas bajo el contrato de currículo 0.1.0, y la práctica en `inventory-service/steps/m03`: `examples` con el código mostrado en cada lección, `start` para quien estudia, `solution` de referencia y `requests` con los cuerpos de las solicitudes. Los datos de la práctica viven solo en memoria, y la configuración usa solo los paquetes instalados. Ninguna dependencia cambia. El Inventory Service 0.1.0, su conjunto de datos, los IDs de las entradas, los prerrequisitos y las 74 entradas planificadas restantes no cambian. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia, código y resultados esperados.

## Alcance de la evidencia

Los casos fijos están en `cases.json`. El comando `python -m scripts.lesson_smoke` inicia cada comando de servidor publicado en `127.0.0.1`, con un puerto efímero, una vez para `urllib` y otra para curl, envía las solicitudes publicadas en orden y compara estado, media type, headers seleccionados y cuerpos exactos. Las pruebas exigen que los comandos, archivos y respuestas mostrados en los tres idiomas sean esos casos y archivos. El Markdown de las lecciones nunca se ejecuta.

Sin verificar: las respuestas de quien estudia a las actividades guiadas, salvo mediante la solución de referencia; Windows PowerShell más allá de la regla documentada de `curl.exe`; y la calidad del texto, que las comprobaciones de estructura no juzgan. La variable de entorno de la lección de configuración y los mensajes de inicio y cierre se comprobaron a mano solo en Linux.

## Criterios de aceptación

- [ ] AC-05.01 · Cierre del sprint anterior registrado y gobernanza sin cambios
- [ ] AC-05.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-05.03 · Exactamente siete lecciones del M03, 21 archivos localizados
- [ ] AC-05.04 · Estructura controlada de lección y navegación validadas
- [ ] AC-05.05 · 106 IDs, rutas y dependencias preservados; 74 entradas planificadas
- [ ] AC-05.06 · Los comandos, el código y las respuestas publicados coinciden con los casos fijos
- [ ] AC-05.07 · Carpetas examples, start y solution separadas y coherentes con las lecciones
- [ ] AC-05.08 · Práctica solo en loopback, con datos ficticios y sin credenciales reales
- [ ] AC-05.09 · Pruebas negativas del smoke, del parser y de la publicación
- [ ] AC-05.10 · Seis checks obligatorios aprobados con logs reales
- [ ] AC-05.11 · Codex Review en el HEAD exacto y auditoría separada
- [ ] AC-05.12 · Squash autorizado y cierre posterior al merge
