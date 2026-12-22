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
