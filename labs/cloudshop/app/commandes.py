from http_common import serve
from orders_logic import calculate

def route(h):
    if h.command == "POST" and h.route_path == "/internal/orders":
        data = h.body()
        status, result = calculate(data.get("product"),data.get("quantity"))
        return h.send(status,result)
    h.send(404, {"error":"Route inconnue"})

if __name__ == "__main__":
    serve("commandes", route)
