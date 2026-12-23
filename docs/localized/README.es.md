# FastAPI Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estudia. Comprende. Practica.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, FastAPI Study Guide. Rayo rosa dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica." width="100%" />

<p align="center"><strong>Elige tu idioma</strong><br/><sub>Disponible en 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estudia. Comprende. Practica.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/badge-es.svg" alt="Explora Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-python-es.svg" alt="Estudia Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-git-es.svg" alt="Estudia Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-sql-es.svg" alt="Estudia SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-terminal-es.svg" alt="Estudia Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-http-api-es.svg" alt="Estudia HTTP &amp; API" width="207" height="34" /></a>
  <a href="README.es.md" title="Guía actual"><img src="../assets/learning-hub/study-fastapi-es.svg" alt="Estudia FastAPI (Guía actual)" width="207" height="34" /></a>
  <br/><sub>Guía actual: FastAPI</sub>
</p>
<p align="center"><a href="../specs/learning-hub-foundation/related-guides.es.md">Temas de estudio relacionados: FastAPI, Python, Git, SQL, Terminal y HTTP &amp; API</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Creado y mantenido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnología e integración continua</strong></p>
<p align="center">
  <a href="../../requirements/runtime.txt"><img alt="FastAPI 0.168.4" src="https://img.shields.io/badge/FastAPI-0.168.4-BE185D" /></a>
  <a href="../../requirements/runtime.txt"><img alt="Pydantic 2.14.4" src="https://img.shields.io/badge/Pydantic-2.14.4-BE185D" /></a>
  <a href="../../requirements/runtime.txt"><img alt="SQLAlchemy 2.1.10" src="https://img.shields.io/badge/SQLAlchemy-2.1.10-176B87" /></a>
  <a href="../adr/0010-platform-compatibility.es.md"><img alt="Platforms Ubuntu · Windows · macOS" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows%20%C2%B7%20macOS-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Herramientas y dependencias</strong></p>
<p align="center">
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../../requirements/runtime.txt"><img alt="Dependencies exact versions and hashes" src="https://img.shields.io/badge/Dependencies-exact%20versions%20and%20hashes-176B87" /></a>
  <img alt="No third-party API" src="https://img.shields.io/badge/Third--party%20API-none-334155" />
</p>

<hr />

<p align="center"><strong>Pruebas y ejecución</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Ubuntu 162 PASS" src="https://img.shields.io/badge/Ubuntu-162%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Windows 162 PASS" src="https://img.shields.io/badge/Windows-162%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml"><img alt="macOS weekly run" src="https://img.shields.io/badge/macOS-weekly%20run-334155" /></a>
</p>

<hr />

<p align="center"><strong>Documentación e integridad del repositorio</strong></p>
<p align="center">
  <a href="../../scripts/curriculum_qa.py"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Curriculum QA PASS" src="https://img.shields.io/badge/Curriculum%20QA-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Learning Hub contract PASS" src="https://img.shields.io/badge/Learning%20Hub%20contract-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Visual assets PASS" src="https://img.shields.io/badge/Visual%20assets-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Ingeniería y desarrollo</strong></p>
<p align="center">
  <a href="../../projects/inventory-crud-api/README.es.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-BE185D" /></a>
  <a href="../specs/project-foundation/specification.es.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-BE185D" /></a>
  <a href="../../reference/path-operation-parameters/README.es.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-BE185D" /></a>
</p>

<sub>Snapshot de calidad verificado: <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530">GitHub Actions run 51204284530</a> en el árbol 88e1dc32, main 38cf858, 23/12/2026 UTC. Los conteos son snapshots, no métricas en vivo. Ubuntu y Windows ejecutan las mismas 162 pruebas, 129 del repositorio y 33 con FastAPI; no sumes los sistemas. macOS se ejecuta una vez por semana y antes de cada release.</sub>
<!-- technical-badges:end -->

</div>

Una guía gratuita e independiente de FastAPI en inglés, portugués brasileño y español. Estudia path operations y enrutamiento, modelos y validación con Pydantic, dependencias, errores y respuestas, persistencia con SQLAlchemy y Alembic, autenticación y autorización, pruebas, trabajo asíncrono y contratos OpenAPI, y luego practica con proyectos y entrevistas técnicas.

## Cómo estudiar

Empieza por M00 y sigue el orden indicado: el [currículo completo](../curriculum.es.md) lista todas las entradas. Lee la lección, ejecuta el ejemplo, luego haz el ejercicio en la carpeta `start` y compáralo con `solution`. Usa M10 para los proyectos, M11 como referencia y M12 para quizzes, desafíos y entrevistas.

## Requisitos

Puedes leer la guía en el navegador. Para ejecutar los ejemplos, necesitas Git, Python 3.12 y curl (`curl.exe` en Windows): [M00 muestra la preparación](../../modules/m00/python-environment/README.es.md), con un entorno virtual y las versiones exactas de las bibliotecas. Todo se ejecuta en tu propia máquina, en `127.0.0.1`, con SQLite y datos ficticios. No hace falta ningún servicio de pago ni API de terceros.

## Ruta de estudio

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primera entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeros pasos y entorno</td><td><a href="../../modules/m00/what-is-fastapi/README.es.md">Qué es FastAPI</a></td><td align="right">8</td></tr>
  <tr><td>M01</td><td>Path operations y enrutamiento</td><td><a href="../../modules/m01/path-operations/README.es.md">Path operations y métodos HTTP</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Modelos Pydantic y validación</td><td><a href="../../modules/m02/pydantic-basics/README.es.md">Modelos de Pydantic v2</a></td><td align="right">9</td></tr>
  <tr><td>M03</td><td>Dependencias y estructura de la aplicación</td><td><a href="../../modules/m03/dependency-injection/README.es.md">Inyección de dependencias con Depends</a></td><td align="right">7</td></tr>
  <tr><td>M04</td><td>Errores y respuestas</td><td><a href="../../modules/m04/http-exception/README.es.md">Lanzar HTTPException</a></td><td align="right">7</td></tr>
  <tr><td>M05</td><td>Persistencia, ORM y migraciones</td><td><a href="../../modules/m05/sqlite-and-sqlalchemy/README.es.md">SQLite y SQLAlchemy 2.x</a></td><td align="right">9</td></tr>
  <tr><td>M06</td><td>Autenticación, autorización y seguridad</td><td><a href="../../modules/m06/security-fundamentals/README.es.md">Fundamentos de seguridad para APIs</a></td><td align="right">9</td></tr>
  <tr><td>M07</td><td>Pruebas de aplicaciones FastAPI</td><td><a href="../../modules/m07/testing-strategy/README.es.md">Una estrategia de pruebas para APIs</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>Async, tareas en segundo plano y rendimiento</td><td><a href="../../modules/m08/sync-vs-async/README.es.md">Path operations síncronas o asíncronas</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>OpenAPI, contratos y versionado</td><td><a href="../../modules/m09/openapi-generation/README.es.md">Cómo FastAPI genera OpenAPI</a></td><td align="right">7</td></tr>
  <tr><td>M10</td><td>Proyectos prácticos</td><td><a href="../../projects/inventory-crud-api/README.es.md">Inventory CRUD API</a></td><td align="right">8</td></tr>
  <tr><td>M11</td><td>Referencia de FastAPI</td><td><a href="../../reference/path-operation-parameters/README.es.md">Parámetros de path operations</a></td><td align="right">12</td></tr>
  <tr><td>M12</td><td>Práctica y entrevistas técnicas</td><td><a href="../../quizzes/junior/README.es.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 13 · Entradas publicadas: 106 · Proyectos: 8 · Quizzes: 36 · Desafíos: 12 · Preguntas técnicas: 24 · Simulaciones: 3

Versión 1.0.0 · [Notas de la release](../releases/v1.0.0.es.md)

## Identidad visual

La [identidad visual V1](../assets/learning-hub/README.es.md) documenta la marca del rayo, los créditos y las descargas.

## Recursos

- [Roadmap de sprints](../roadmap.es.md)
- [Especificación del proyecto](../specs/project-foundation/specification.es.md)
- [Preparación del entorno Python](../../modules/m00/python-environment/README.es.md)
- [Autores de la guía](AUTHORS.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)

Ramon Rodriguez mantiene este proyecto independiente, sin afiliación ni respaldo de los autores de FastAPI ni de las otras herramientas.
