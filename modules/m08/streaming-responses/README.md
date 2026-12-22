# Streaming and Large Responses

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Stream large results without loading everything into memory

## Prerequisites

[Background Tasks](../background-tasks/README.md), with the environment active and the terminal in the repository folder.

## Concepts

A normal answer is built completely in memory before it is sent. With an export of a million rows, a few clients are enough to use all the memory. `StreamingResponse` receives a generator and sends each part as it is produced.

The size is not known at the start, so there is no `Content-Length`: HTTP/1.1 uses `Transfer-Encoding: chunked`. The client begins to receive immediately.

The data source must also come in parts. With SQLAlchemy, `yield_per` reads the rows in blocks. Join several lines in each part, because one part per line costs a lot.

## Examples

The example exports a CSV and compares the memory of the two ways:

The example is the file `inventory-service/steps/m08/examples/streaming.py`:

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

Run the example in one terminal:

```bash
python -m uvicorn streaming:app --app-dir inventory-service/steps/m08/examples --host 127.0.0.1 --port 8000
```

Send these requests from a second terminal (on Windows, write curl.exe instead of curl):

```bash
curl -i http://127.0.0.1:8000/movements.csv
curl http://127.0.0.1:8000/memory-comparison
```

## Expected results

These are the status, the media type and the body of each response, in the same order:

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

The header `transfer-encoding: chunked` shows that the size was not known. With 20,000 rows, the version in parts used at least 10 times less memory. The first line of the CSV contains the names of the columns.

## Common errors

Building the complete list and passing it to `StreamingResponse`: the memory was already used. Closing the session before the generator ends: open it inside the generator. Changing the status in the middle: it was already sent, so check everything before the first part.

## Safety

If a failure happens in the middle, the client receives an incomplete file, so the client needs a way to notice, such as a count of rows. In CSV files opened in a spreadsheet, a text that starts with `=` becomes a formula: treat texts written by users.

## Guided activity

Work in the file `inventory-service/steps/m08/start/main.py`. Run it with this command, and restart it after each change:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m08/start --host 127.0.0.1 --port 8000
```

GET /products.csv builds the whole text. Change it to a generator that opens its own session and use `StreamingResponse`. With `curl -i`, confirm the header `transfer-encoding`.

## Summary

Produce, send and forget each part, from the database to the network.

## Navigation

[Guide](../../../README.md) · [Previous: Background Tasks](../background-tasks/README.md) · [Next: Middleware and Request Timing](../middleware/README.md)
