# Headers de resposta e Location

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir headers de resposta, incluindo Location para recursos criados

## Pré-requisitos

[Classes de resposta e media types](../response-classes/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Headers dizem coisas sobre a resposta: onde está o novo recurso, por quanto tempo ela pode ser guardada, qual cookie manter. Declare um argumento do tipo `Response` e mude seus headers; o FastAPI os junta à resposta normal.

Depois de uma criação, o 201 costuma vir com `Location`, o endereço do novo recurso. `app.url_path_for` o monta a partir do nome da função da rota, então o endereço acompanha qualquer mudança no path.

`Cache-Control` diz a navegadores e proxies se eles podem reaproveitar a resposta. `set_cookie` escreve o header Set-Cookie com suas opções de proteção.

## Exemplos

Cache, o endereço de um produto criado e um cookie:

O exemplo é o arquivo `inventory-service/steps/m04/examples/response_headers.py`:

```python
from fastapi import FastAPI, HTTPException, Response, status

app = FastAPI(title="Response headers")
products = {1: "USB-C cable 1 m"}


@app.get("/products/{product_id}")
def read_product(product_id: int, response: Response):
    if product_id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found.")
    response.headers["Cache-Control"] = "private, max-age=60"
    return {"id": product_id, "name": products[product_id]}


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(name: str, response: Response):
    product_id = max(products) + 1
    products[product_id] = name
    response.headers["Location"] = app.url_path_for("read_product", product_id=product_id)
    return {"id": product_id, "name": name}


@app.get("/theme")
def choose_theme(response: Response):
    response.set_cookie("theme", "dark", max_age=3600, httponly=True, samesite="lax")
    return {"theme": "dark"}
```

Execute o exemplo em um terminal:

```bash
python -m uvicorn response_headers:app --app-dir inventory-service/steps/m04/examples --host 127.0.0.1 --port 8000
```

Envie estas requisições de um segundo terminal (no Windows, escreva curl.exe no lugar de curl):

```bash
curl -i http://127.0.0.1:8000/products/1
curl -i -X POST "http://127.0.0.1:8000/products?name=HDMI%20cable"
curl http://127.0.0.1:8000/products/2
curl -i http://127.0.0.1:8000/theme
curl -i http://127.0.0.1:8000/products/9
```

## Resultados esperados

Estes são o status, o media type e o corpo de cada resposta, na mesma ordem:

```text
200 application/json
cache-control: private, max-age=60
{"id":1,"name":"USB-C cable 1 m"}

201 application/json
location: /products/2
{"id":2,"name":"HDMI cable"}

200 application/json
{"id":2,"name":"HDMI cable"}

200 application/json
set-cookie: theme=dark; HttpOnly; Max-Age=3600; Path=/; SameSite=lax
{"theme":"dark"}

404 application/json
{"detail":"Product not found."}
```

O valor em `location` funciona: a requisição seguinte o usou e encontrou o produto. O cookie veio com HttpOnly, validade de uma hora e SameSite. Um produto desconhecido recebe 404.

## Erros comuns

Mudar o argumento `Response` e retornar outro objeto de resposta: os headers do primeiro se perdem, então defina-os no que você retorna. Escrever o endereço à mão: ele fica errado quando um prefixo muda. Guardar dados privados em cache com public: um proxy compartilhado poderia entregá-los a outra pessoa.

## Segurança

Cookies de sessão precisam de `httponly`, `samesite` e, fora do seu computador, `secure=True`. Para respostas com dados pessoais, use `Cache-Control: no-store`.

## Atividade guiada

Trabalhe no arquivo `inventory-service/steps/m04/start/main.py`. Execute-o com este comando e reinicie-o depois de cada mudança:

```bash
python -m uvicorn main:app --app-dir inventory-service/steps/m04/start --host 127.0.0.1 --port 8000
```

Faça POST /products responder com `Location`, montado com `app.url_path_for("read_product", sku=product.sku)`. Peça o endereço recebido e confirme que ele responde 200.

## Resumo

Use o argumento `Response` para headers, `url_path_for` para endereços e as opções de proteção nos cookies.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Classes de resposta e media types](../response-classes/README.pt-BR.md) · [Próxima: Paginação, filtros e ordenação](../pagination/README.pt-BR.md)
