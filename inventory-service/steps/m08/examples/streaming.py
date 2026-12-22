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
