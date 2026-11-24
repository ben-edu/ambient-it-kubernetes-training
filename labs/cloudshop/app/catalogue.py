import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from http_common import serve

PRODUCTS = [{"id":"P01","name":"Clavier","price_cents":2500},
            {"id":"P02","name":"Souris","price_cents":1500},
            {"id":"P03","name":"Casque","price_cents":4000}]
MESSAGE = os.environ.get("SHOP_MESSAGE","Bienvenue dans CloudShop")
MODE = os.environ.get("CLOUDSHOP_MODE","microservices")
ORDERS_URL = os.environ.get("ORDERS_URL","http://commandes:8080")
if MODE not in ("monolithe","microservices"):
    raise SystemExit("CLOUDSHOP_MODE invalide")
if MODE == "microservices":
    u = urlsplit(ORDERS_URL)
    if u.scheme != "http" or not u.hostname or u.username or u.password or u.path not in ("","/") or u.query or u.fragment:
        raise SystemExit("ORDERS_URL invalide : URL HTTP interne attendue")
else:
    from orders_logic import calculate

def route(h):
    if h.command == "GET" and h.route_path == "/":
        return h.send(200, Path(__file__).with_name("index.html").read_text(), "text/html")
    if h.command == "GET" and h.route_path == "/api/products":
        return h.send(200, PRODUCTS)
    if h.command == "POST" and h.route_path == "/api/orders":
        body = h.body()
        pid = body.get("product_id")
        if not isinstance(pid,str):
            return h.send(400, {"error":"Identifiant produit requis"})
        product = next((p for p in PRODUCTS if p["id"] == pid), None)
        if product is None:
            return h.send(404, {"error":"Produit inconnu"})
        quantity = body.get("quantity")
        if MODE == "monolithe":
            status, result = calculate(product, quantity)
        else:
            request = Request(ORDERS_URL.rstrip("/")+"/internal/orders",
                data=json.dumps({"product":product,"quantity":quantity}).encode(),
                headers={"Content-Type":"application/json"},method="POST")
            try:
                with urlopen(request, timeout=2) as response:
                    status, result = response.status, json.load(response)
            except HTTPError as exc:
                if exc.code == 400:
                    status, result = 400, json.load(exc)
                else:
                    status, result = 503, {"error":"Service Commandes indisponible"}
            except (URLError, TimeoutError, OSError, ValueError):
                status, result = 503, {"error":"Service Commandes indisponible"}
        return h.send(status,result)
    h.send(404, {"error":"Route inconnue"})

if __name__ == "__main__":
    serve("monolithe" if MODE == "monolithe" else "catalogue",route,mode=MODE,shop_message=MESSAGE)
