# FastAPI Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estude. Entenda. Pratique.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, FastAPI Study Guide. Raio rosa dentro de chaves de código e hexágono ciano, com um livro aberto. Estude. Entenda. Pratique." width="100%" />

<p align="center"><strong>Escolha seu idioma</strong><br/><sub>Disponível em 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estude. Entenda. Pratique.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/badge-pt-br.svg" alt="Explore o Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-python-pt-br.svg" alt="Estude Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-git-pt-br.svg" alt="Estude Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-sql-pt-br.svg" alt="Estude SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-terminal-pt-br.svg" alt="Estude Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-http-api-pt-br.svg" alt="Estude HTTP &amp; API" width="207" height="34" /></a>
  <a href="README.pt-BR.md" title="Guia atual"><img src="../assets/learning-hub/study-fastapi-pt-br.svg" alt="Estude FastAPI (Guia atual)" width="207" height="34" /></a>
  <br/><sub>Guia atual: FastAPI</sub>
</p>
<p align="center"><a href="../specs/learning-hub-foundation/related-guides.pt-BR.md">Temas de estudo relacionados: FastAPI, Python, Git, SQL, Terminal e HTTP &amp; API</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Criado e mantido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnologia e integração contínua</strong></p>
<p align="center">
  <a href="../../requirements/runtime.txt"><img alt="FastAPI 0.168.4" src="https://img.shields.io/badge/FastAPI-0.168.4-BE185D" /></a>
  <a href="../../requirements/runtime.txt"><img alt="Pydantic 2.14.4" src="https://img.shields.io/badge/Pydantic-2.14.4-BE185D" /></a>
  <a href="../../requirements/runtime.txt"><img alt="SQLAlchemy 2.1.10" src="https://img.shields.io/badge/SQLAlchemy-2.1.10-176B87" /></a>
  <a href="../adr/0010-platform-compatibility.pt-BR.md"><img alt="Platforms Ubuntu · Windows · macOS" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows%20%C2%B7%20macOS-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Ferramentas e dependências</strong></p>
<p align="center">
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../../requirements/runtime.txt"><img alt="Dependencies exact versions and hashes" src="https://img.shields.io/badge/Dependencies-exact%20versions%20and%20hashes-176B87" /></a>
  <img alt="No third-party API" src="https://img.shields.io/badge/Third--party%20API-none-334155" />
</p>

<hr />

<p align="center"><strong>Testes e execução</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Ubuntu 162 PASS" src="https://img.shields.io/badge/Ubuntu-162%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Windows 162 PASS" src="https://img.shields.io/badge/Windows-162%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/workflows/quality.yml"><img alt="macOS weekly run" src="https://img.shields.io/badge/macOS-weekly%20run-334155" /></a>
</p>

<hr />

<p align="center"><strong>Documentação e integridade do repositório</strong></p>
<p align="center">
  <a href="../../scripts/curriculum_qa.py"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Curriculum QA PASS" src="https://img.shields.io/badge/Curriculum%20QA-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Learning Hub contract PASS" src="https://img.shields.io/badge/Learning%20Hub%20contract-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530"><img alt="Visual assets PASS" src="https://img.shields.io/badge/Visual%20assets-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Engenharia e desenvolvimento</strong></p>
<p align="center">
  <a href="../../projects/inventory-crud-api/README.pt-BR.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-BE185D" /></a>
  <a href="../specs/project-foundation/specification.pt-BR.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-BE185D" /></a>
  <a href="../../reference/path-operation-parameters/README.pt-BR.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-BE185D" /></a>
</p>

<sub>Snapshot de qualidade verificado: <a href="https://github.com/RamonRDR/fastapi-study-guide/actions/runs/51204284530">GitHub Actions run 51204284530</a> na árvore 88e1dc32, main 38cf858, 23/12/2026 UTC. Contagens são snapshots, não métricas ao vivo. Ubuntu e Windows executam os mesmos 162 testes, 129 do repositório e 33 com o FastAPI; não some os sistemas. O macOS executa uma vez por semana e antes de cada release.</sub>
<!-- technical-badges:end -->

</div>

Um guia gratuito e independente de FastAPI em inglês, português do Brasil e espanhol. Estude path operations e roteamento, modelos e validação com Pydantic, dependências, erros e respostas, persistência com SQLAlchemy e Alembic, autenticação e autorização, testes, trabalho assíncrono e contratos OpenAPI, depois pratique em projetos e entrevistas técnicas.

## Como estudar

Comece pelo M00 e siga a sequência abaixo: o [currículo completo](../curriculum.pt-BR.md) lista todas as entradas. Leia a lição, execute o exemplo, depois faça o exercício na pasta `start` e compare com `solution`. Use o M10 para projetos, o M11 como referência e o M12 para quizzes, desafios e entrevistas.

## Pré-requisitos

Você pode ler o guia no navegador. Para executar os exemplos, você precisa de Git, Python 3.12 e curl (`curl.exe` no Windows): [o M00 mostra a preparação](../../modules/m00/python-environment/README.pt-BR.md), com um ambiente virtual e as versões exatas das bibliotecas. Tudo executa na sua própria máquina, em `127.0.0.1`, com SQLite e dados fictícios. Nenhum serviço pago ou API de terceiros é necessário.

## Roteiro de estudos

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primeira entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeiros passos e ambiente</td><td><a href="../../modules/m00/what-is-fastapi/README.pt-BR.md">O que é o FastAPI</a></td><td align="right">8</td></tr>
  <tr><td>M01</td><td>Path operations e roteamento</td><td><a href="../../modules/m01/path-operations/README.pt-BR.md">Path operations e métodos HTTP</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Modelos Pydantic e validação</td><td><a href="../../modules/m02/pydantic-basics/README.pt-BR.md">Modelos do Pydantic v2</a></td><td align="right">9</td></tr>
  <tr><td>M03</td><td>Dependências e estrutura da aplicação</td><td><a href="../../modules/m03/dependency-injection/README.pt-BR.md">Injeção de dependências com Depends</a></td><td align="right">7</td></tr>
  <tr><td>M04</td><td>Erros e respostas</td><td><a href="../../modules/m04/http-exception/README.pt-BR.md">Lançando HTTPException</a></td><td align="right">7</td></tr>
  <tr><td>M05</td><td>Persistência, ORM e migrations</td><td><a href="../../modules/m05/sqlite-and-sqlalchemy/README.pt-BR.md">SQLite e SQLAlchemy 2.x</a></td><td align="right">9</td></tr>
  <tr><td>M06</td><td>Autenticação, autorização e segurança</td><td><a href="../../modules/m06/security-fundamentals/README.pt-BR.md">Fundamentos de segurança para APIs</a></td><td align="right">9</td></tr>
  <tr><td>M07</td><td>Testes de aplicações FastAPI</td><td><a href="../../modules/m07/testing-strategy/README.pt-BR.md">Uma estratégia de testes para APIs</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>Async, tarefas em segundo plano e desempenho</td><td><a href="../../modules/m08/sync-vs-async/README.pt-BR.md">Path operations síncronas ou assíncronas</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>OpenAPI, contratos e versionamento</td><td><a href="../../modules/m09/openapi-generation/README.pt-BR.md">Como o FastAPI gera o OpenAPI</a></td><td align="right">7</td></tr>
  <tr><td>M10</td><td>Projetos práticos</td><td><a href="../../projects/inventory-crud-api/README.pt-BR.md">Inventory CRUD API</a></td><td align="right">8</td></tr>
  <tr><td>M11</td><td>Referência do FastAPI</td><td><a href="../../reference/path-operation-parameters/README.pt-BR.md">Parâmetros de path operations</a></td><td align="right">12</td></tr>
  <tr><td>M12</td><td>Prática e entrevistas técnicas</td><td><a href="../../quizzes/junior/README.pt-BR.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 13 · Entradas publicadas: 106 · Projetos: 8 · Quizzes: 36 · Desafios: 12 · Perguntas técnicas: 24 · Simulados: 3

Versão 1.0.0 · [Notas da release](../releases/v1.0.0.pt-BR.md)

## Identidade visual

A [identidade visual V1](../assets/learning-hub/README.pt-BR.md) documenta a marca do raio, os créditos e os downloads.

## Recursos

- [Roadmap das sprints](../roadmap.pt-BR.md)
- [Especificação do projeto](../specs/project-foundation/specification.pt-BR.md)
- [Preparação do ambiente Python](../../modules/m00/python-environment/README.pt-BR.md)
- [Autores do guia](AUTHORS.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)

Ramon Rodriguez mantém este projeto independente, sem afiliação ou endosso dos autores do FastAPI ou das outras ferramentas.
