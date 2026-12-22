# Classes de resposta e media types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Retornar JSON, texto simples, arquivos e streams com a classe de resposta correta

## Pré-requisitos

[Um contrato de erro consistente](../error-contract/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

JSON é só o padrão. Uma classe de resposta define o media type e como o conteúdo é enviado: `PlainTextResponse`, `HTMLResponse`, `FileResponse`, `StreamingResponse` e `RedirectResponse`.

Com `response_class` no decorator, você retorna o conteúdo e a documentação mostra o tipo certo. Quando você retorna o próprio objeto de resposta, o FastAPI o envia como está, sem `response_model`.

`FileResponse` envia um arquivo em partes, sem carregá-lo inteiro. `StreamingResponse` envia o que um gerador produz, pedaço por pedaço, o que é bom para uma exportação longa.

## Exemplos

Um texto, uma página, um arquivo, um CSV produzido linha a linha e um redirecionamento:

O exemplo é o arquivo `inventory-service/steps/m04/examples/response_classes.py`:

```python
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse, RedirectResponse, StreamingResponse

app = FastAPI(title="Response classes")
MANUAL = Path(__file__).parent / "files" / "lamp-manual.txt"


@app.get("/label", response_class=PlainTextResponse)
def read_label():
    return "CBL-001 | USB-C cable 1 m"


@app.get("/panel", response_class=HTMLResponse)
def read_panel():
    return "<h1>Inventory</h1>"


@app.get("/manual")
def download_manual():
    return FileResponse(MANUAL, media_type="text/plain", filename="lamp-manual.txt")


def csv_rows():
    yield "sku,quantity\n"
    for sku, quantity in (("CBL-001", 120), ("LMP-001", 15)):
        yield f"{sku},{quantity}\n"


@app.get("/export")
def export_products():
    return StreamingResponse(csv_rows(), media_type="text/csv")


@app.get("/manuals/lamp")
def old_manual_address():
    return RedirectResponse("/manual", status_code=308)
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn response_classes:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/label
curl -i http://127.0.0.1:8000/panel
curl -i http://127.0.0.1:8000/manual
curl -i http://127.0.0.1:8000/export
curl -i http://127.0.0.1:8000/manuals/lamp
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 text/plain
CBL-001 | USB-C cable 1 m

200 text/html
<h1>Inventory</h1>

200 text/plain
content-disposition: attachment; filename="lamp-manual.txt"
Desk lamp LMP-001
Use a bulb of up to 10 W.

200 text/csv
sku,quantity
CBL-001,120
LMP-001,15

308
location: /manual
```

Cada resposta tem seu media type. `content-disposition` pede ao navegador que baixe o arquivo com aquele nome. O 308 não tem corpo: `location` diz onde o recurso está agora.

## Erros comuns

Retornar um dicionário em uma rota com `PlainTextResponse`: o servidor responde 500, porque esperava texto. Um erro no meio de um stream: o status 200 já foi enviado, então confira o que puder antes de começar. Um caminho relativo de arquivo: ele depende da pasta de onde o servidor foi iniciado, então monte-o a partir de `__file__`.

## Segurança

Nunca monte um caminho de arquivo com um valor do cliente; use um identificador e procure o caminho em uma lista sua. Ao colocar dados em HTML, faça o escape, porque um nome poderia conter um script.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Adicione GET /products/{sku}/label, que responde text/plain com o SKU e o nome, separados por uma barra vertical. Mantenha o 404 para produtos desconhecidos.

## Resumo

Escolha a classe conforme o conteúdo e lembre que um objeto de resposta retornado sai como está.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Um contrato de erro consistente](../error-contract/README.pt-BR.md) · [Próxima: Headers de resposta e Location](../response-headers/README.pt-BR.md)
