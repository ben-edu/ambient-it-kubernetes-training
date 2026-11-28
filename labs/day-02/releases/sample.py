"""Executed inside existing Catalogue, directly against the temporary Service."""
import collections, json, sys, time, urllib.error, urllib.request

def valid(d, allowed):
    v=d.get('order_version'); name=d.get('order_instance')
    msg='Commande simulée acceptée'+(' — Merci pour votre commande' if v=='1.1' else '')
    return name in allowed and allowed[name]==v and d.get('product_id')=='P01' and d.get('quantity')==2 and d.get('total_cents')==5000 and d.get('message')==msg

def main():
    allowed=json.loads(sys.argv[1]); count=int(sys.argv[2]); assert count in (8,30)
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    versions=collections.Counter(); instances=collections.Counter(); errors=0
    for n in range(1,count+1):
        start=time.monotonic(); status=None; data={}; error=None
        try:
            req=urllib.request.Request('http://release-commandes:8080/internal/orders',data=b'{"product":{"id":"P01","price_cents":2500},"quantity":2}',headers={'Content-Type':'application/json','Connection':'close'})
            with opener.open(req,timeout=3) as r:
                status=r.status; data=json.load(r)
            if status!=200 or not valid(data,allowed): error='contrat ou destination inattendue'
        except urllib.error.HTTPError as e: status=e.code; error='HTTPError'
        except Exception as e: error=type(e).__name__
        if error: errors+=1
        else: versions[data['order_version']]+=1; instances[data['order_instance']]+=1
        print(json.dumps({'sample':n,'http':status,'version':data.get('order_version') if isinstance(data,dict) else None,'instance':data.get('order_instance') if isinstance(data,dict) else None,'ms':round((time.monotonic()-start)*1000,1),'error':error}),flush=True)
        time.sleep(.2)
    print('SAMPLES',json.dumps({'count':count,'versions':dict(versions),'instances':dict(instances),'errors':errors}),flush=True)
    if errors: return 1
    if len(set(allowed.values()))==2 and len(versions)!=2:
        print('CANARY_PARTIAL — une seule version observée',flush=True)
    return 0

if __name__=='__main__': sys.exit(main())
