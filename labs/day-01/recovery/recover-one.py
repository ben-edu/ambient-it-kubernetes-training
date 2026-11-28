"""J1-PM-06: one normal deletion, structural proof only. Run via recover-one.sh."""
import json
import subprocess
import time
import sys

NS = "cloudshop"
CTX = "k3d-cloudshop-k8s"
EXPECTED_IMAGES = {
    "catalogue": "docker.io/library/cloudshop-catalogue:1.0",
    "commandes": "docker.io/library/cloudshop-commandes:1.0",
}
mutation_attempted = False

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def command(*args, timeout=20):
    cmd = ["kubectl", "--context", CTX, "-n", NS, *args]
    return subprocess.run(cmd, check=True, text=True, capture_output=True, timeout=timeout).stdout

def items(kind):
    return json.loads(command("--request-timeout=10s", "get", kind, "-o", "json"))["items"]

def uid(obj):
    return obj["metadata"]["uid"]

def name(obj):
    return obj["metadata"]["name"]

def owner(obj, kind, expected_uid):
    return any(r.get("controller") is True and r.get("kind")==kind and r.get("uid")==expected_uid
               for r in obj["metadata"].get("ownerReferences", []))

def ready(p):
    return (p["status"].get("phase") == "Running"
            and not p["metadata"].get("deletionTimestamp")
            and any(c["type"]=="Ready" and c["status"]=="True" for c in p["status"].get("conditions", [])))

def identity(p):
    return {"uid":uid(p), "node":p["spec"]["nodeName"], "ip":p["status"]["podIP"],
            "restarts":sum(c["restartCount"] for c in p["status"]["containerStatuses"])}

def snapshot():
    ds={name(x):x for x in items("deployments")}
    rs=items("replicasets")
    pods=items("pods")
    sv={name(x):x for x in items("services")}
    es=items("endpointslices")
    state={"deployments":{}, "replicasets":{}, "pods":{}, "services":{}, "endpoints":{}}
    require(set(ds)==set(sv)==set(EXPECTED_IMAGES), "Deux Deployments et Services CloudShop attendus")
    for app, count in (("catalogue",1),("commandes",3)):
        d=ds[app]
        st=d["status"]
        require(d["spec"]["replicas"]==count and st.get("observedGeneration",0)>=d["metadata"]["generation"]
                and all(st.get(k,0)==count for k in ("replicas","updatedReplicas","readyReplicas","availableReplicas")),
                f"{app}: état Deployment non convergé")
        require(not d["spec"].get("paused",False), f"{app}: Deployment suspendu")
        owned=[r for r in rs if owner(r,"Deployment",uid(d)) and r["spec"].get("replicas",0)>0]
        require(len(owned)==1 and owned[0]["spec"]["replicas"]==count, f"{app}: ReplicaSet actif inattendu")
        r=owned[0]
        ps=[p for p in pods if p["metadata"].get("labels",{}).get("app")==app]
        require(len(ps)==count and all(ready(p) and owner(p,"ReplicaSet",uid(r)) for p in ps),
                f"{app}: Pods ou propriétaires inattendus")
        require(all([c["image"] for c in p["spec"]["containers"]]==[EXPECTED_IMAGES[app]] for p in ps),
                f"{app}: image inattendue")
        pod_state={name(p):identity(p) for p in ps}
        service=sv[app]
        spec=service["spec"]
        require(spec["type"]=="ClusterIP" and spec.get("selector")=={"app":app}
                and spec.get("clusterIP") not in (None,"","None"), f"{app}: Service inattendu")
        endpoints={}
        for sl in es:
            if sl["metadata"].get("labels",{}).get("kubernetes.io/service-name")!=app:
                continue
            require(owner(sl,"Service",uid(service)), f"{app}: EndpointSlice non gérée par le Service attendu")
            for e in sl["endpoints"]:
                c=e.get("conditions",{})
                if c.get("ready") is not True or c.get("terminating",False):
                    continue
                t=e.get("targetRef",{})
                require(t.get("kind")=="Pod" and t.get("name") in pod_state, f"{app}: destination inconnue")
                p=pod_state[t["name"]]
                require(t.get("uid")==p["uid"] and p["ip"] in e["addresses"], f"{app}: destination incohérente")
                endpoints[t["name"]]=p["uid"]
        require(set(endpoints)==set(pod_state), f"{app}: endpoints prêts incomplets")
        state["deployments"][app]={"uid":uid(d),"generation":d["metadata"]["generation"],"replicas":count}
        state["replicasets"][app]=uid(r)
        state["pods"][app]=pod_state
        state["services"][app]={"uid":uid(service),"ip":spec["clusterIP"]}
        state["endpoints"][app]=endpoints
    return state

def compare(before, after, victim):
    for k in ("deployments","replicasets","services"):
        require(before[k]==after[k], f"{k}: modification non attendue")
    require(before["pods"]["catalogue"]==after["pods"]["catalogue"], "Catalogue a changé")
    old=before["pods"]["commandes"]
    new=after["pods"]["commandes"]
    require(victim not in new, "Ancien Pod encore présent")
    kept={n:p for n,p in old.items() if n!=victim}
    require(all(new.get(n)==p for n,p in kept.items()), "Un survivant a changé")
    created=set(new)-set(old)
    require(len(created)==1, "Un seul nouveau nom attendu")
    replacement=created.pop()
    require(new[replacement]["uid"] not in {p["uid"] for p in old.values()}, "UID nouveau attendu")
    return replacement

def main():
    global mutation_attempted
    before=snapshot()
    print("BEFORE",json.dumps(before,ensure_ascii=False,sort_keys=True),flush=True)
    for n,p in sorted(before["pods"]["commandes"].items()):
        print(n,p["uid"],p["node"])
    victim=input("Nom exact d'un Pod Commandes proposé : ").strip()
    require(victim in before["pods"]["commandes"], "Cible hors liste")
    require(input("Confirmer en tapant SUPPRIMER "+victim+" : ")=="SUPPRIMER "+victim,"Confirmation refusée")
    require(snapshot()==before, "État changé depuis le relevé ; aucune suppression")
    start=time.monotonic()
    print("ACTION: kubectl delete pod",victim,"-n cloudshop --timeout=90s",flush=True)
    mutation_attempted=True
    print(command("delete","pod",victim,"--timeout=90s",timeout=100),end="",flush=True)
    print(command("rollout","status","deployment/commandes","--timeout=120s",timeout=130),end="",flush=True)
    deadline=time.monotonic()+45
    while True:
        try:
            after=snapshot()
            replacement=compare(before,after,victim)
            break
        except (RuntimeError, subprocess.SubprocessError) as e:
            if time.monotonic()>=deadline:
                raise RuntimeError(f"Convergence non confirmée : {e}") from e
            print("OBSERVATION_EN_ATTENTE",str(e),flush=True)
            time.sleep(2)
    print("AFTER",json.dumps(after,ensure_ascii=False,sort_keys=True))
    print("NEW_POD",replacement,after["pods"]["commandes"][replacement]["uid"])
    print("DELETE_ROLLOUT_ENDPOINTS_SECONDS",round(time.monotonic()-start,3))
    print("CLASS_RECOVERY_OBJECTS_PASS")

if __name__=="__main__":
    try:
        main()
    except (Exception, KeyboardInterrupt) as e:
        print("STOP:",str(e),file=sys.stderr)
        if isinstance(e,subprocess.CalledProcessError):
            print(e.stderr or e.stdout or "",file=sys.stderr)
        print("Ne pas relancer delete ; conserver les sorties." if mutation_attempted else "Aucune suppression envoyée.",file=sys.stderr)
        sys.exit(1)
