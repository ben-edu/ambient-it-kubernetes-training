"""Finite sequential sampling from Catalogue; no retry and no persistent orders."""
import collections,datetime,http.client,json,socket,sys,time,urllib.request,urllib.error

def validate(d):
    v=d.get('order_version')
    msg='Commande simulée acceptée'+(' — Merci pour votre commande' if v=='1.1' else '')
    return v in ('1.0','1.1') and d.get('product_id')=='P01' and d.get('quantity')==2 and d.get('total_cents')==5000 and bool(d.get('order_instance')) and d.get('message')==msg

def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()

def main():
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    counts=collections.Counter(); errors=0; total=0; start=time.monotonic()
    print('TRAFFIC_START',stamp(),socket.gethostname(),flush=True)
    while time.monotonic()-start<90:
        total+=1; t=time.monotonic(); begin=stamp()
        status=None; data={}; error=None
        try:
            req=urllib.request.Request('http://127.0.0.1:8080/api/orders',data=b'{"product_id":"P01","quantity":2}',headers={'Content-Type':'application/json'})
            with opener.open(req,timeout=3) as r:
                status=r.status; data=json.load(r)
            if status!=200 or not validate(data): error='contrat inattendu'
        except urllib.error.HTTPError as e: status=e.code; error='HTTPError'
        except (OSError,ValueError,TypeError,AttributeError,http.client.HTTPException) as e: error=type(e).__name__
        if error: errors+=1
        else: counts[data['order_version']]+=1
        print(json.dumps({'sample':total,'start_utc':begin,'end_utc':stamp(),'duration_ms':round((time.monotonic()-t)*1000,1),'http':status,'version':data.get('order_version') if isinstance(data,dict) else None,'instance':data.get('order_instance') if isinstance(data,dict) else None,'error':error},ensure_ascii=False),flush=True)
        time.sleep(.5)
    print('TRAFFIC_END',stamp(),json.dumps({'samples':total,'valid_versions':dict(counts),'errors':errors}),flush=True)
    return 1 if errors or not total else 0

if __name__=='__main__': sys.exit(main())
