"""CLASS J1-PM-04: run inside Catalogue, not on the host. No persisted orders."""
import json
import socket
import time
import urllib.request
from urllib.error import URLError, HTTPError

opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def request(url, data=None):
    req=urllib.request.Request(url,data=data,headers={"Content-Type":"application/json"} if data else {})
    with opener.open(req,timeout=5) as response:
        if response.status!=200: raise RuntimeError(f"HTTP {response.status}")
        return json.load(response)

# Catalogue has no Service yet; use loopback *inside* its Pod.
# Commandes is addressed through the existing internal ClusterIP Service.
for attempt in range(1,7):
    try:
        addr=socket.gethostbyname("commandes")
        request("http://commandes:8080/health")
        products=request("http://127.0.0.1:8080/api/products")
        if len(products)!=3: raise RuntimeError("Unexpected product count")
        result=request("http://127.0.0.1:8080/api/orders",b'{"product_id":"P01","quantity":2}')
        if result.get("total_cents")!=5000 or result.get("order_version")!="1.0":
            raise RuntimeError("Unexpected order result: "+json.dumps(result))
    except (URLError,OSError,TimeoutError) as exc:
        # HTTPError is a subclass of URLError; do not retry an unexpected 4xx.
        if isinstance(exc,HTTPError) and exc.code!=503: raise
        print("ATTEMPT",attempt,str(exc),flush=True)
        if attempt==6: raise
        time.sleep(3)
    else:
        print("DNS_COMMANDES",addr)
        print("PRODUCTS",len(products))
        print("ORDER_HTTP=200",json.dumps(result,ensure_ascii=False))
        print("CLASS_CLOUDSHOP_INTERNAL_PASS")
        break
