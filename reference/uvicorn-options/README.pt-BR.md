# Opções do uvicorn

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar as entradas da categoria Opções do uvicorn por finalidade, assinatura, exemplo e a lição que ensina o assunto

## Como usar esta página

Cada entrada tem a finalidade, a opção, um exemplo e a lição que ensina o assunto. Rode os comandos na pasta de uma aplicação, ou com `--app-dir`, e pare o servidor com Ctrl+C.

## --host and --port

Onde o servidor escuta. 127.0.0.1 aceita só o seu computador; 0.0.0.0 aceita a rede.

Assinatura:

```text
--host TEXT --port INTEGER
```

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Lição: [ASGI e o servidor Uvicorn](../../modules/m00/asgi-and-uvicorn/README.pt-BR.md)

## --app-dir

A pasta onde o servidor procura o módulo `main`. Este guia a usa para rodar cada etapa a partir da raiz.

Assinatura:

```text
--app-dir TEXT
```

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m00/solution
```

Lição: [Sua primeira aplicação FastAPI](../../modules/m00/first-application/README.pt-BR.md)

## --reload

Reinicia quando um arquivo muda. Só para desenvolvimento: não funciona junto com vários workers.

Assinatura:

```text
--reload
```

```bash
python -m uvicorn main:app --reload
```

Lição: [Recarga automática, logs e depuração](../../modules/m00/reload-and-debugging/README.pt-BR.md)

## --workers

Quantos processos respondem às requisições. Cada um tem a sua memória, então dados compartilhados precisam ficar em um banco.

Assinatura:

```text
--workers INTEGER
```

```bash
python -m uvicorn main:app --workers 2
```

Lição: [Workers, concorrência e limites](../../modules/m08/workers-and-concurrency/README.pt-BR.md)

## --log-level

Quanto o servidor escreve. `--no-access-log` esconde só a linha de cada requisição.

Assinatura:

```text
--log-level LEVEL
```

```bash
python -m uvicorn main:app --log-level warning
```

Só nesta referência. Lição relacionada: [Recarga automática, logs e depuração](../../modules/m00/reload-and-debugging/README.pt-BR.md)

## --limit-concurrency

Acima desse número de conexões e tarefas, o servidor responde 503 em vez de esperar.

Assinatura:

```text
--limit-concurrency INTEGER
```

```bash
python -m uvicorn main:app --limit-concurrency 100
```

Lição: [Workers, concorrência e limites](../../modules/m08/workers-and-concurrency/README.pt-BR.md)

## --forwarded-allow-ips

Confia no endereço e no protocolo enviados por um proxy, só vindos destes IPs. Não use `*` em uma rede aberta.

Assinatura:

```text
--proxy-headers --forwarded-allow-ips TEXT
```

```bash
python -m uvicorn main:app --proxy-headers --forwarded-allow-ips 127.0.0.1
```

Só nesta referência. Lição relacionada: [Segredos, limites de taxa e hardening](../../modules/m06/secrets-and-hardening/README.pt-BR.md)

## --timeout-graceful-shutdown

Quantos segundos o servidor espera pelas requisições abertas antes de parar.

Assinatura:

```text
--timeout-graceful-shutdown INTEGER
```

```bash
python -m uvicorn main:app --timeout-graceful-shutdown 20
```

Só nesta referência. Lição relacionada: [Lifespan: inicialização e encerramento](../../modules/m03/lifespan/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Padrões do SQLAlchemy](../sqlalchemy-patterns/README.pt-BR.md)
