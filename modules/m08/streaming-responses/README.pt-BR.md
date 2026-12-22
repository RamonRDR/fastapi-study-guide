# Streaming e respostas grandes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar resultados grandes por streaming sem carregar tudo na memória

## Pré-requisitos

[Tarefas em segundo plano](../background-tasks/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Uma resposta normal é montada inteira na memória antes de ser enviada. Com uma exportação de um milhão de linhas, poucos clientes bastam para usar toda a memória. `StreamingResponse` recebe um gerador e envia cada parte conforme ela é produzida.

O tamanho não é conhecido no início, então não há `Content-Length`: o HTTP/1.1 usa `Transfer-Encoding: chunked`. O cliente começa a receber imediatamente.

A fonte dos dados também precisa vir em partes. Com SQLAlchemy, `yield_per` lê as linhas em blocos. Junte várias linhas em cada parte, porque uma parte por linha custa caro.

## Exemplos

O exemplo exporta um CSV e compara a memória dos dois jeitos:

O exemplo é o arquivo `inventory-service/steps/m08/examples/streaming.py`:

```python
import csv
import io
import tracemalloc
from collections.abc import Iterator
from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.responses import StreamingResponse

app = FastAPI(title="Streaming")
Rows = Annotated[int, Query(ge=1, le=1_000_000)]


def movements(rows: int) -> Iterator[dict]:
    """In a real application, a query that reads in blocks."""
    for number in range(1, rows + 1):
        yield {"id": number, "sku": f"CBL-{number % 3 + 1:03}", "change": number % 7 - 3}


def csv_lines(rows: Iterator[dict]) -> Iterator[str]:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, ["id", "sku", "change"])
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
        if buffer.tell() > 16_384:
            yield buffer.getvalue()
            buffer.seek(0)
            buffer.truncate()
    yield buffer.getvalue()


@app.get("/movements.csv")
def export(rows: Rows = 4):
    headers = {"Content-Disposition": 'attachment; filename="movements.csv"'}
    return StreamingResponse(csv_lines(movements(rows)), media_type="text/csv", headers=headers)


def peak_memory(work) -> int:
    tracemalloc.start()
    work()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak


# async, so that no other request uses memory while it measures. Only for this comparison.
@app.get("/memory-comparison")
async def compare():
    complete = peak_memory(lambda: "".join(csv_lines(iter(list(movements(20_000))))))
    streamed = peak_memory(lambda: [None for _ in csv_lines(movements(20_000))])
    return {"rows": 20_000, "streaming_uses_at_least_10_times_less": streamed * 10 < complete}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn streaming:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/movements.csv
curl http://127.0.0.1:8000/memory-comparison
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 text/csv
transfer-encoding: chunked
content-disposition: attachment; filename="movements.csv"
id,sku,change
1,CBL-002,-2
2,CBL-003,-1
3,CBL-001,0
4,CBL-002,1

200 application/json
{"rows":20000,"streaming_uses_at_least_10_times_less":true}
```

O header `transfer-encoding: chunked` mostra que o tamanho não era conhecido. Com 20.000 linhas, a versão em partes usou pelo menos 10 vezes menos memória. A primeira linha do CSV contém os nomes das colunas.

## Erros comuns

Montar a lista completa e passá-la a `StreamingResponse`: a memória já foi usada. Fechar a sessão antes de o gerador terminar: abra-a dentro do gerador. Mudar o status no meio: ele já foi enviado, então confira tudo antes da primeira parte.

## Segurança

Se uma falha acontece no meio, o cliente recebe um arquivo incompleto, então ele precisa de um jeito de perceber, como uma contagem de linhas. Em arquivos CSV abertos em uma planilha, um texto que começa com `=` vira fórmula: trate os textos escritos por usuários.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m08/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

GET /products.csv monta o texto inteiro. Mude-o para um gerador que abre a própria sessão e use `StreamingResponse`. Com `curl -i`, confirme o header `transfer-encoding`.

## Resumo

Produza, envie e esqueça cada parte, do banco até a rede.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tarefas em segundo plano](../background-tasks/README.pt-BR.md) · [Próxima: Middleware e tempo de requisição](../middleware/README.pt-BR.md)
