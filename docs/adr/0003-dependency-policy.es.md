# Política de dependencias y fijación de versiones

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después de su squash autorizado. Las afirmaciones de implementación siguen limitadas a evidencias verificadas.

Esta es la primera guía del Learning Hub cuyo contenido necesita paquetes de terceros. Los validadores, las herramientas de QA y sus pruebas unitarias usan solo la biblioteca estándar de Python. El stack de FastAPI (hoy FastAPI, uvicorn, SQLAlchemy, Alembic, PyJWT, pwdlib con argon2-cffi y python-multipart, con sus dependencias; httpx se añade en el sprint que lo necesite primero) se declara con versiones exactas en `requirements/runtime.in` y se instala únicamente desde `requirements/runtime.txt`, un lock con hashes SHA-256 para cada paquete, usando `--require-hashes` y solo wheels. Un job dedicado del CI instala el lock en un entorno virtual aislado y ejecuta el smoke fijo en loopback; los sprints siguientes añaden ejemplos, soluciones y desafíos a ese job. Las actualizaciones se hacen en PRs enfocados, con el motivo, la fecha de verificación y las versiones cambiadas; el validador rechaza pins laxos, entradas sin hash y diferencias entre la entrada y el lock. Las lecciones citan las versiones verificadas; cualquier otra versión no está verificada.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
