"""Run in the Catalogue Pod: 30 simulated orders, no persisted business data."""
import json
import sys
import time
import urllib.request
from collections import Counter

expected=set(sys.argv[1:])
if len(expected)!=3:
    raise SystemExit("STOP: three distinct expected Pod names required")
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
counts=Counter({name:0 for name in expected})
ok=0
try:
    for i in range(30):
        req=urllib.request.Request(
            "http://127.0.0.1:8080/api/orders",
            data=b'{"product_id":"P01","quantity":2}',
            headers={"Content-Type":"application/json"},
            method="POST")
        with opener.open(req,timeout=5) as response:
            result=json.load(response)
            if response.status!=200 or result.get("total_cents")!=5000 or result.get("order_version")!="1.0":
                raise RuntimeError("Unexpected order response")
            name=result.get("order_instance")
            if name not in expected:
                raise RuntimeError("Unexpected order instance: "+str(name))
            counts[name]+=1
            ok+=1
        time.sleep(0.3)
finally:
    print("HTTP_200_VALIDATED",ok,flush=True)
    for name,count in sorted(counts.items()):
        print("INSTANCE",name,count,flush=True)
# No retries within a batch; incomplete observations remain visible.
if ok!=30:
    raise SystemExit("TRAFFIC_INCOMPLETE")
if any(count==0 for count in counts.values()):
    print("CLASS_TRAFFIC_PARTIAL: 30 commandes valides, répartition incomplètement observée",flush=True)
    sys.exit(2)
print("CLASS_TRAFFIC_DISTRIBUTION_OBSERVED",flush=True)
