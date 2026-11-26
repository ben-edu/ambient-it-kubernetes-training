#!/usr/bin/env python3
"""PREP: bounded cumulative load test, ENV-01, no persistent workload changes."""
import concurrent.futures as cf
import json
import os
import shutil
import statistics
import subprocess
import time

os.environ["KUBECONFIG"] = os.path.expanduser("~/.cloudshop-kubeconfig")
def k(*args, **kw):
    return subprocess.check_output(["kubectl", *args], text=True, timeout=30, **kw).strip()
assert k("config","view","--minify","-o","jsonpath={.clusters[0].cluster.server}") == "https://127.0.0.1:16443"
assert len(k("get","nodes","--no-headers").splitlines()) == 3
namespaces = ["cloudshop","cloudshop-storage","cloudshop-db","cloudshop-gitops","argocd",
              "cloudshop-logging","cloudshop-metrics","cert-manager","opentelemetry-operator-system","cloudshop-tracing"]
def snapshot():
    items = json.loads(k("get","pods","-A","-o","json"))["items"]
    out = {}
    for p in items:
        m, s = p["metadata"],p["status"]
        if m["namespace"] not in namespaces or s["phase"] == "Succeeded":
            continue
        cs = s.get("containerStatuses", [])
        assert s["phase"] == "Running" and cs and all(c["ready"] for c in cs), (m["namespace"],m["name"],s["phase"])
        out[m["namespace"]+"/"+m["name"]] = [m["uid"],sum(c["restartCount"] for c in cs)]
    assert all(any(x.startswith(n+"/") for x in out) for n in namespaces), "Missing namespace workloads"
    return out
def memory():
    with open("/proc/meminfo") as f:
        return {x.split(":")[0]:int(x.split()[1]) for x in f if ":" in x and x.split()[1].isdigit()}
def cpu():
    with open("/proc/stat") as f:
        a = list(map(int,f.readline().split()[1:9]))
    return sum(a), a[3], a[4]
def db():
    state = k("-n","cloudshop-db","exec","pg-primary-0","--","psql","-X","-U","postgres","-d","cloudshop","-Atc",
              "SELECT application_name||'|'||state||'|'||sync_state FROM pg_stat_replication;")
    assert "cloudshop-standby|streaming|async" in state.splitlines(), state
    print("DB_REPLICATION",state,flush=True)
def argo():
    state = k("-n","argocd","get","applications.argoproj.io","cloudshop-gitops","-o","jsonpath={.status.sync.status} {.status.health.status}")
    assert state == "Synced Healthy", state
    print("ARGO",state,flush=True)
before = snapshot()
db(); argo()
assert memory()["MemAvailable"] >= 2*1024*1024, "Insufficient initial available memory"
pods = json.loads(k("-n","cloudshop-gitops","get","pods","-l","app=commandes","-o","json"))["items"]
assert len(pods) == 2 and len({p["spec"]["nodeName"] for p in pods}) == 2
print("BASELINE_READY_PODS",len(before),flush=True)
print("TARGET_PODS",[(p["metadata"]["name"],p["spec"]["nodeName"]) for p in pods],flush=True)
remote = r'''
import concurrent.futures as cf
import json, time, urllib.request
url="http://commandes.cloudshop-gitops.svc.cluster.local:8080/internal/orders"
data=json.dumps({"product":{"id":"P01","price_cents":2500},"quantity":2}).encode()
def client(_):
    end=time.monotonic()+60
    ok=0; errors=0; lat=[]; instances={}
    while time.monotonic()<end and ok+errors<120:
        start=time.monotonic()
        try:
            req=urllib.request.Request(url,data=data,headers={"Content-Type":"application/json"})
            with urllib.request.urlopen(req,timeout=3) as r:
                payload=json.load(r)
                assert r.status==200 and payload["total_cents"]==5000
            ok+=1
            lat.append(round((time.monotonic()-start)*1000,3))
            instance=payload["order_instance"]
            instances[instance]=instances.get(instance,0)+1
        except Exception:
            errors+=1
        time.sleep(max(0,0.5-(time.monotonic()-start)))
    return {"ok":ok,"errors":errors,"latency_ms":lat,"instances":instances}
with cf.ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(list(pool.map(client,range(2)))))
'''
def load(pod):
    result=subprocess.run(["kubectl","-n","cloudshop-gitops","exec","-i",pod,"--","python","-"],
                          input=remote,text=True,capture_output=True,timeout=90,check=True)
    return json.loads(result.stdout)
def sample(previous):
    m=memory(); current=cpu()
    dt=current[0]-previous[0]
    busy=100*(dt-(current[1]-previous[1])-(current[2]-previous[2]))/max(dt,1)
    wa=100*(current[2]-previous[2])/max(dt,1)
    row={"available_MiB":round(m["MemAvailable"]/1024,1),
         "swap_used_MiB":round((m["SwapTotal"]-m["SwapFree"])/1024,1),
         "cpu_busy_pct":round(busy,1),"iowait_pct":round(wa,1),
         "disk_available_GiB":round(shutil.disk_usage("/").free/2**30,2)}
    print("SAMPLE",json.dumps(row),flush=True)
    return current,row
rows=[]; start=time.monotonic(); previous=cpu()
with cf.ThreadPoolExecutor(max_workers=2) as pool:
    futures=[pool.submit(load,p["metadata"]["name"]) for p in pods]
    while not all(f.done() for f in futures):
        time.sleep(2)
        previous,row=sample(previous); rows.append(row)
    clients=[c for f in futures for c in f.result()]
elapsed=round(time.monotonic()-start,3)
lat=sorted(x for c in clients for x in c["latency_ms"])
instances={}
for c in clients:
    for name,count in c["instances"].items(): instances[name]=instances.get(name,0)+count
    print("CLIENT",json.dumps({k:v for k,v in c.items() if k!="latency_ms"}))
assert rows and lat
summary={"elapsed_s":elapsed,"clients":len(clients),"ok":sum(c["ok"] for c in clients),
         "errors":sum(c["errors"] for c in clients),"median_ms":statistics.median(lat),
         "p95_ms":lat[max(0,(95*len(lat)+99)//100-1)],
         "min_available_MiB":min(r["available_MiB"] for r in rows),
         "max_swap_used_MiB":max(r["swap_used_MiB"] for r in rows),
         "max_sample_cpu_busy_pct":max(r["cpu_busy_pct"] for r in rows),
         "max_sample_iowait_pct":max(r["iowait_pct"] for r in rows),
         "min_disk_available_GiB":min(r["disk_available_GiB"] for r in rows),
         "instances":instances}
print("LOAD_SUMMARY",json.dumps(summary),flush=True)
after=snapshot()
assert before==after,"Pod identity or restart count changed"
db(); argo()
print("UNCHANGED_READY_PODS",len(after),flush=True)
subprocess.run(["kubectl","top","pods","-A"],timeout=30,check=False)
assert len(clients)==4 and all(c["ok"]>=100 and c["errors"]==0 for c in clients)
assert summary["min_available_MiB"]>=1024,"Less than 1GiB available during sampled load"
print("CUMULATIVE_LOAD_PASS")
