"""Read-only curated diagnostic output. No Secret, raw events/messages or logs."""
import json
import subprocess
import sys

CTX = "k3d-cloudshop-k8s"
NS = "cloudshop"

def get(kind, namespace=None):
    cmd = ["kubectl", "--context", CTX, "--request-timeout=10s"]
    if namespace:
        cmd += ["-n", namespace]
    cmd += ["get", kind, "-o", "json"]
    return json.loads(subprocess.check_output(cmd, text=True, timeout=15, stderr=subprocess.PIPE))["items"]

def meta(o):
    m = o["metadata"]
    return {"name": m["name"], "uid": m["uid"]}

def cond(o, name):
    return next((c.get("status") for c in o.get("status", {}).get("conditions", []) if c.get("type")==name), None)

def pod(p):
    s = p.get("status", {})
    m = p["metadata"]
    return {**meta(p), "node":p.get("spec", {}).get("nodeName"), "labels":m.get("labels", {}),
            "owners":[{"kind":r.get("kind"),"name":r.get("name"),"uid":r.get("uid")} for r in m.get("ownerReferences", []) if r.get("controller")],
            "phase":s.get("phase"), "ready":cond(p,"Ready"),
            "restarts":[{"name":c.get("name"),"count":c.get("restartCount")} for c in s.get("containerStatuses", [])]}

def service(s):
    v=s["spec"]
    return {**meta(s), "type":v.get("type"), "selector":v.get("selector",{}),
            "ports":[{"port":p.get("port"),"targetPort":p.get("targetPort"),"protocol":p.get("protocol")} for p in v.get("ports",[])]}

def endpoint(e):
    return {**meta(e),"service":e["metadata"].get("labels",{}).get("kubernetes.io/service-name"),
            "endpoints":[{"addresses":x.get("addresses",[]),"ready":x.get("conditions",{}).get("ready"),
                          "targetKind":x.get("targetRef",{}).get("kind"),"targetName":x.get("targetRef",{}).get("name"),
                          "targetUID":x.get("targetRef",{}).get("uid")} for x in e.get("endpoints",[])]}

def event(e):
    r=e.get("involvedObject", {})
    return {"type":e.get("type"),"reason":e.get("reason"),"count":e.get("count"),
            "objectKind":r.get("kind"),"objectName":r.get("name"),
            "lastTimestamp":e.get("lastTimestamp") or e.get("eventTime")}

def emit(label, rows):
    print(label, json.dumps(rows, ensure_ascii=False, sort_keys=True), flush=True)

def main(mode):
    if mode=="inspect":
        emit("NODES", [{**meta(n),"ready":cond(n,"Ready"),"version":n.get("status",{}).get("nodeInfo",{}).get("kubeletVersion"),
                       "runtime":n.get("status",{}).get("nodeInfo",{}).get("containerRuntimeVersion")} for n in get("nodes")])
        emit("DEPLOYMENTS", [{**meta(d),"desired":d["spec"].get("replicas"),"ready":d.get("status",{}).get("readyReplicas")} for d in get("deployments",NS)])
        emit("PODS", [pod(p) for p in get("pods",NS)])
        emit("SERVICES", [service(s) for s in get("services",NS)])
        emit("ENDPOINTSLICES", [endpoint(e) for e in get("endpointslices",NS)])
        print("INSPECT_READ — vues non atomiques; pas de test HTTP ni de preuve du mode proxy")
    elif mode=="events":
        emit("RESTARTS", [{**meta(p),"restarts":pod(p)["restarts"]} for p in get("pods",NS)])
        emit("EVENT_REASONS", [event(e) for e in get("events",NS)])
        print("EVENTS_READ — absence de lignes ne prouve pas absence de panne")
    else:
        raise ValueError("mode")

if __name__=="__main__":
    try:
        if len(sys.argv)!=2:
            raise ValueError("mode")
        main(sys.argv[1])
    except (Exception, KeyboardInterrupt):
        print("STOP: lecture incomplète; conserver sorties expurgées, aucun correctif automatique.",file=sys.stderr)
        sys.exit(1)
