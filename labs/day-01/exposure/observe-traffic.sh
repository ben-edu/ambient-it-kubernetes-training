#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source guard.sh
[[ "$(kubectl -n cloudshop get deploy catalogue -o jsonpath='{.spec.replicas}/{.status.availableReplicas}')" == 1/1 ]] || stop "Catalogue doit rester à 1/1"
[[ "$(kubectl -n cloudshop get deploy commandes -o jsonpath='{.spec.replicas}/{.status.availableReplicas}')" == 3/3 ]] || stop "Commandes doit être à 3/3"
[[ "$(kubectl -n cloudshop get svc commandes -o jsonpath='{.spec.type}/{.spec.selector.app}/{.spec.sessionAffinity}/{.spec.internalTrafficPolicy}')" == ClusterIP/commandes/None/Cluster ]] || stop "Politique Service inattendue"
# EndpointSlice is observed before the test, not proof of data-plane convergence.
slices=$(kubectl -n cloudshop get endpointslices -l kubernetes.io/service-name=commandes -o json)
pods=$(kubectl -n cloudshop get pods -l app=commandes -o json)
names=$(python3 - "$slices" "$pods" <<'PY'
import json,sys
s,p=map(json.loads,sys.argv[1:])
ready={e["targetRef"]["name"] for item in s["items"] for e in item["endpoints"]
       if e.get("conditions",{}).get("ready") is True
       and not e.get("conditions",{}).get("terminating",False)
       and e.get("targetRef",{}).get("kind")=="Pod"}
current={i["metadata"]["name"] for i in p["items"] if not i["metadata"].get("deletionTimestamp")}
if len(ready)!=3 or ready!=current:
    raise SystemExit("STOP: trois endpoints prêts et trois Pods attendus")
print(" ".join(sorted(ready)))
PY
)
read -r -a expected <<< "$names"
printf 'READY_ENDPOINT %s\n' "${expected[@]}"
kubectl -n cloudshop exec -i deploy/catalogue -- python - "${expected[@]}" < traffic.py
