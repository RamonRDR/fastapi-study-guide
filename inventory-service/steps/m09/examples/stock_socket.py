from fastapi import FastAPI, WebSocket, WebSocketDisconnect, WebSocketException, status

app = FastAPI(title="Stock by WebSocket")
stock = {"CBL-001": 120}


@app.get("/stock/{sku}")
def read_stock(sku: str):
    return {"sku": sku, "quantity": stock.get(sku, 0)}


@app.websocket("/stock/{sku}/changes")
async def follow_stock(socket: WebSocket, sku: str):
    if sku not in stock:
        raise WebSocketException(status.WS_1008_POLICY_VIOLATION, "Unknown product.")
    await socket.accept()
    try:
        while True:
            change = await socket.receive_json()
            stock[sku] += int(change["change"])
            await socket.send_json({"sku": sku, "quantity": stock[sku]})
    except WebSocketDisconnect:
        pass  # The client closed the connection.
