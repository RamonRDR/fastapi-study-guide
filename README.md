# FastAPI Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

<div align="center">

### Study. Understand. Practice.

<img src="docs/assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, FastAPI Study Guide. Pink lightning bolt inside cyan code braces and hexagon, with an open book. Study. Understand. Practice." width="100%" />

<p align="center"><strong>Choose your language</strong><br/><sub>Available in 3 languages</sub></p>
<p align="center">
  <a href="README.md"><img src="docs/assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="docs/localized/README.pt-BR.md"><img src="docs/assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="docs/localized/README.es.md"><img src="docs/assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Study. Understand. Practice.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/README.md"><img src="docs/assets/learning-hub/badge-en.svg" alt="Explore Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-python-en.svg" alt="Study Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-git-en.svg" alt="Study Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-sql-en.svg" alt="Study SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-terminal-en.svg" alt="Study Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-http-api-en.svg" alt="Study HTTP &amp; API" width="207" height="34" /></a>
  <a href="README.md" title="Current guide"><img src="docs/assets/learning-hub/study-fastapi-en.svg" alt="Study FastAPI (Current guide)" width="207" height="34" /></a>
  <br/><sub>Current guide: FastAPI</sub>
</p>
<p align="center"><a href="docs/specs/learning-hub-foundation/related-guides.md">Related learning topics: FastAPI, Python, Git, SQL, Terminal and HTTP &amp; API</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Created and maintained by Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Technology &amp; Continuous Integration</strong></p>
<p align="center">
  <a href="requirements/runtime.txt"><img alt="FastAPI 0.168.4" src="https://img.shields.io/badge/FastAPI-0.168.4-BE185D" /></a>
  <a href="requirements/runtime.txt"><img alt="Pydantic 2.14.4" src="https://img.shields.io/badge/Pydantic-2.14.4-BE185D" /></a>
  <a href="requirements/runtime.txt"><img alt="SQLAlchemy 2.1.10" src="https://img.shields.io/badge/SQLAlchemy-2.1.10-176B87" /></a>
  <a href="docs/adr/0010-platform-compatibility.md"><img alt="Platforms Ubuntu · Windows · macOS" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows%20%C2%B7%20macOS-334155" /></a>
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Tools &amp; Dependencies</strong></p>
<p align="center">
  <a href=".github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="requirements/runtime.txt"><img alt="Dependencies exact versions and hashes" src="https://img.shields.io/badge/Dependencies-exact%20versions%20and%20hashes-176B87" /></a>
  <img alt="No third-party API" src="https://img.shields.io/badge/Third--party%20API-none-334155" />
</p>

<hr />

<p align="center"><strong>Testing &amp; Execution</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Ubuntu 162 PASS" src="https://img.shields.io/badge/Ubuntu-162%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Windows 162 PASS" src="https://img.shields.io/badge/Windows-162%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml"><img alt="macOS weekly run" src="https://img.shields.io/badge/macOS-weekly%20run-334155" /></a>
</p>

<hr />

<p align="center"><strong>Documentation &amp; Repository Integrity</strong></p>
<p align="center">
  <a href="scripts/curriculum_qa.py"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Curriculum QA PASS" src="https://img.shields.io/badge/Curriculum%20QA-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Learning Hub contract PASS" src="https://img.shields.io/badge/Learning%20Hub%20contract-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Visual assets PASS" src="https://img.shields.io/badge/Visual%20assets-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Engineering &amp; Development</strong></p>
<p align="center">
  <a href="projects/inventory-crud-api/README.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-BE185D" /></a>
  <a href="docs/specs/project-foundation/specification.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-BE185D" /></a>
  <a href="reference/path-operation-parameters/README.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-BE185D" /></a>
</p>

<sub>Verified quality snapshot: <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530">GitHub Actions run 51204284530</a> on tree 88e1dc32, main 38cf858, 2026-12-23 UTC. Counts are snapshots, not live metrics. Ubuntu and Windows run the same 162 tests, 129 of the repository and 33 with FastAPI; do not sum the systems. macOS runs once a week and before each release.</sub>
<!-- technical-badges:end -->

</div>

A free, independent guide to FastAPI in English, Brazilian Portuguese and Spanish. Study path operations and routing, Pydantic models and validation, dependencies, errors and responses, persistence with SQLAlchemy and Alembic, authentication and authorization, tests, async work and OpenAPI contracts, then apply them in projects and technical interview practice.

## How to study

Start with M00 and follow the sequence below: the [full curriculum](docs/curriculum.md) lists every entry. Read the lesson, run its example, then complete the exercise in the `start` folder and compare it with `solution`. Use M10 for projects, M11 for reference and M12 for quizzes, challenges and interview practice.

## Prerequisites

You can read the guide in a browser. To run the examples, you need Git, Python 3.12 and curl (`curl.exe` on Windows): [M00 shows the setup](modules/m00/python-environment/README.md), with a virtual environment and the exact versions of the libraries. Everything runs on your own machine, on `127.0.0.1`, with SQLite and fictional data. No paid service or third-party API is required.

## Learning roadmap

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Module</th><th scope="col">First entry</th><th scope="col">Entries</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Getting Started &amp; Environment</td><td><a href="modules/m00/what-is-fastapi/README.md">What FastAPI Is</a></td><td align="right">8</td></tr>
  <tr><td>M01</td><td>Path Operations &amp; Routing</td><td><a href="modules/m01/path-operations/README.md">Path Operations and HTTP Methods</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Pydantic Models &amp; Validation</td><td><a href="modules/m02/pydantic-basics/README.md">Pydantic v2 Models</a></td><td align="right">9</td></tr>
  <tr><td>M03</td><td>Dependencies &amp; App Structure</td><td><a href="modules/m03/dependency-injection/README.md">Dependency Injection with Depends</a></td><td align="right">7</td></tr>
  <tr><td>M04</td><td>Errors &amp; Responses</td><td><a href="modules/m04/http-exception/README.md">Raising HTTPException</a></td><td align="right">7</td></tr>
  <tr><td>M05</td><td>Persistence, ORM &amp; Migrations</td><td><a href="modules/m05/sqlite-and-sqlalchemy/README.md">SQLite and SQLAlchemy 2.x</a></td><td align="right">9</td></tr>
  <tr><td>M06</td><td>Authentication, Authorization &amp; Security</td><td><a href="modules/m06/security-fundamentals/README.md">Security Fundamentals for APIs</a></td><td align="right">9</td></tr>
  <tr><td>M07</td><td>Testing FastAPI Apps</td><td><a href="modules/m07/testing-strategy/README.md">A Testing Strategy for APIs</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>Async, Background Tasks &amp; Performance</td><td><a href="modules/m08/sync-vs-async/README.md">Sync or Async Path Operations</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>OpenAPI, Contracts &amp; Versioning</td><td><a href="modules/m09/openapi-generation/README.md">How FastAPI Generates OpenAPI</a></td><td align="right">7</td></tr>
  <tr><td>M10</td><td>Practical Projects</td><td><a href="projects/inventory-crud-api/README.md">Inventory CRUD API</a></td><td align="right">8</td></tr>
  <tr><td>M11</td><td>FastAPI Reference</td><td><a href="reference/path-operation-parameters/README.md">Path Operation Parameters</a></td><td align="right">12</td></tr>
  <tr><td>M12</td><td>Practice &amp; Technical Interviews</td><td><a href="quizzes/junior/README.md">Junior Quiz</a></td><td align="right">8</td></tr>
</tbody>
</table>

Modules: 13 · Published entries: 106 · Projects: 8 · Quizzes: 36 · Challenges: 12 · Interview questions: 24 · Mock interviews: 3

Version 1.0.0 · [Release notes](docs/releases/v1.0.0.md)

## Visual identity

The [V1 visual identity](docs/assets/learning-hub/README.md) documents the lightning bolt mark, credits and downloads.

## Resources

- [Sprint roadmap](docs/roadmap.md)
- [Project specification](docs/specs/project-foundation/specification.md)
- [Python environment setup](modules/m00/python-environment/README.md)
- [Guide authors](AUTHORS.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)

Ramon Rodriguez maintains this independent project. It is not affiliated with or endorsed by the authors of FastAPI or of the other tools.
