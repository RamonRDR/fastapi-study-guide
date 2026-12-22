# Chamando sua API com curl e Python

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enviar requisições ao serviço local com curl e urllib e ler status, headers e corpo

## Pré-requisitos

[Recarga automática, logs e depuração](../reload-and-debugging/README.pt-BR.md), com o ambiente ativo e o terminal na pasta do repositório.

## Conceitos

Um cliente é qualquer programa que envia requisições HTTP. Nesta lição você usa dois: o curl, para conferências rápidas no terminal, e o urllib, da biblioteca padrão do Python, para scripts.

Leia sempre três coisas: o status diz o que aconteceu, o header Content-Type diz como interpretar o corpo, e o corpo traz os dados ou o erro.

Os dois clientes tratam erros de formas diferentes. Para o curl, um 404 é uma resposta normal e o comando termina com sucesso. No urllib, um status 4xx ou 5xx lança HTTPError, e esse objeto também funciona como a resposta, com status, headers e corpo.

## Exemplos

Inicie o Inventory Service atual em um terminal:

```bash
python inventory-service/app/main.py --port 8000
```

Em um segundo terminal, envie três requisições. A opção -i mostra o status e os headers:

```bash
curl http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/products/CBL-001
curl -i http://127.0.0.1:8000/products/ZZZ-999
```

No Windows, escreva curl.exe, porque em algumas versões do PowerShell curl é outro comando:

```powershell
curl.exe -i http://127.0.0.1:8000/products/CBL-001
```

O cliente Python está no arquivo call_service.py da pasta de solução do M00. Ele ignora proxies, porque o serviço está no seu próprio computador:

```python
import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def show(path):
    try:
        response = opener.open(BASE + path, timeout=10)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        body = json.load(response)
        print(response.status, response.headers["Content-Type"])
        print(body)


show("/products/CBL-001")
show("/products/ZZZ-999")
```

```bash
python inventory-service/steps/m00/solution/call_service.py
```

## Resultados esperados

Os três corpos do curl são as linhas abaixo. A segunda resposta tem o status 200; a terceira tem o status 404 e o tipo application/problem+json:

```text
{"status":"ok","serviceVersion":"0.1.0"}
{"id":1,"sku":"CBL-001","name":"USB-C cable 1 m","category":"cables","priceCents":1290,"quantity":120}
{"type":"about:blank","title":"Not Found","status":404,"detail":"No product has this SKU."}
```

O cliente Python imprime dicionários, não texto JSON:

```text
200 application/json
{'id': 1, 'sku': 'CBL-001', 'name': 'USB-C cable 1 m', 'category': 'cables', 'priceCents': 1290, 'quantity': 120}
404 application/problem+json
{'type': 'about:blank', 'title': 'Not Found', 'status': 404, 'detail': 'No product has this SKU.'}
```

## Erros comuns

Connection refused: o serviço não está rodando ou usa outra porta. Conferir só se existe um corpo: erros também têm corpo, então olhe primeiro o status. Um HTTPError não tratado no Python: trate-o como no exemplo. Supor que todo erro tem o mesmo formato: aqui o serviço usa um formato próprio, diferente do campo detail que você viu na sua primeira aplicação.

## Segurança

Estas requisições só leem dados fictícios. Ao chamar uma API real, defina um timeout, como no exemplo, e nunca escreva tokens ou senhas no código ou na URL.

## Atividade guiada

Peça /products/abc com curl -i e compare o status com o de ZZZ-999. Um SKU tem formato válido e não existe; o outro nem é um SKU. Depois adicione o mesmo path ao cliente Python e execute-o de novo.

## Resumo

Leia o status, depois o content type, depois o corpo, e lembre que o curl mostra um erro HTTP, enquanto o urllib o lança como exceção.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Recarga automática, logs e depuração](../reload-and-debugging/README.pt-BR.md)
