"""J2-AM-04 dedicated lab. No Docker or network changes. Cleanup only with explicit UID confirmation."""
import ipaddress
import json
import subprocess
import sys
import urllib.request

CTX = 'k3d-cloudshop-k8s'
NODE = 'k3d-cloudshop-k8s-agent-0'
NET = 'k3d-cloudshop-k8s'
NS = 'cloudshop'
NP = 'catalogue-nodeport'
HL = 'commandes-headless'
PORT = 30080
LABEL = 'training.cloudshop/sequence'


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def run(*args, timeout=25):
    return subprocess.check_output(args, text=True, timeout=timeout)


def k(*args, timeout=25):
    return run('kubectl', '--context', CTX, '--request-timeout=15s', *args, timeout=timeout)


def obj(*args):
    return json.loads(k(*args, '-o', 'json'))


def private_v4(value):
    ip = ipaddress.IPv4Address(value)
    return any(ip in ipaddress.IPv4Network(n) for n in ('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16'))


def checked_node_ip():
    n = obj('get', 'node', NODE)
    ips = [a['address'] for a in n['status']['addresses'] if a['type'] == 'InternalIP' and ':' not in a['address']]
    require(len(ips) == 1 and private_v4(ips[0]), 'IPv4 privée du nœud attendue')
    d = json.loads(run('docker', 'inspect', NODE))[0]
    networks = d['NetworkSettings']['Networks']
    require(d['HostConfig']['NetworkMode'] != 'host' and NET in networks and networks[NET]['IPAddress'] == ips[0], 'IP du nœud non confirmée sur le bridge dédié')
    net = json.loads(run('docker', 'network', 'inspect', NET))[0]
    require(net['Driver'] == 'bridge' and (net.get('Options') or {}).get('com.docker.network.bridge.gateway_mode_ipv4', 'nat') == 'nat', 'Bridge NAT attendu')
    ids = run('docker', 'ps', '-q').split()
    require(bool(ids), 'Conteneurs k3d absents')
    for c in json.loads(run('docker', 'inspect', *ids)):
        for container_port, bindings in (c['NetworkSettings'].get('Ports') or {}).items():
            for binding in bindings or []:
                require(str(binding.get('HostPort')) != str(PORT) and container_port != f'{PORT}/tcp', 'Publication Docker 30080 détectée')
    return ips[0]


def service(name):
    return obj('-n', NS, 'get', 'service', name)


def validate_service(s, name):
    spec = s['spec']
    require(s['metadata']['name'] == name and s['metadata']['namespace'] == NS and s['metadata'].get('labels', {}).get(LABEL) == 'j2-am-04', 'Service temporaire non identifié')
    expected_app = 'catalogue' if name == NP else 'commandes'
    require(spec.get('selector') == {'app': expected_app}, 'Selector inattendu')
    ports = spec['ports']
    require(len(ports) == 1 and ports[0]['port'] == ports[0]['targetPort'] == 8080 and ports[0]['protocol'] == 'TCP', 'Ports inattendus')
    if name == NP:
        require(spec['type'] == 'NodePort' and ports[0].get('nodePort') == PORT and spec.get('clusterIP') not in (None, '', 'None'), 'NodePort inattendu')
    else:
        require(spec['type'] == 'ClusterIP' and spec.get('clusterIP') == 'None', 'Headless inattendu')
    return s['metadata']['uid']


def ready_pods(app, count):
    items = obj('-n', NS, 'get', 'pods', '-l', 'app='+app)['items']
    require(len(items) == count and all(not p['metadata'].get('deletionTimestamp') and p['status'].get('phase') == 'Running' and any(c['type']=='Ready' and c['status']=='True' for c in p['status'].get('conditions', [])) for p in items), 'Pods prêts attendus')
    result = {p['status']['podIP']: p['metadata']['name'] for p in items}
    require(len(result) == count and all(private_v4(ip) for ip in result), 'Adresses IPv4 privées distinctes attendues')
    return result


def check_info(info, app, name):
    require(info.get('component') == app and info.get('version') == '1.0' and info.get('instance') == name, 'Identité/version HTTP inattendue')


def start():
    for name in (NP, HL):
        require(not k('-n', NS, 'get', 'svc', name, '--ignore-not-found', '-o', 'name').strip(), 'Collision '+name)
    for s in obj('get', 'svc', '-A')['items']:
        require(all(p.get('nodePort') != PORT for p in s['spec'].get('ports', [])), 'NodePort déjà attribué')
    print('NODE_IP_VERIFIEE', checked_node_ip())
    print('PORT_MAPPING_CHECK_OK — contrôle local seulement ; validation isolation par formateur obligatoire')


def nodeport():
    uid = validate_service(service(NP), NP)
    ip = checked_node_ip()
    names = ready_pods('catalogue', 1)
    url = f'http://{ip}:{PORT}/info'
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(url, timeout=5) as r:
        require(r.status == 200 and r.geturl() == url, 'HTTP/réponse redirigée inattendue')
        data = json.load(r)
    check_info(data, 'catalogue', next(iter(names.values())))
    print('NODEPORT_HTTP=200', url, 'SERVICE_UID', uid, json.dumps(data, ensure_ascii=False))


# Executed inside the selected Catalogue container; no DNS utility/pull needed.
HEADLESS_CODE = '''import json, socket, sys, time, urllib.request
expected = json.loads(sys.argv[1])
name = "commandes-headless.cloudshop.svc.cluster.local"
for attempt in range(6):
    try:
        ips = {x[4][0] for x in socket.getaddrinfo(name, 8080, socket.AF_INET, socket.SOCK_STREAM)}
    except socket.gaierror:
        ips = set()
    if ips == set(expected):
        break
    time.sleep(2)
else:
    raise SystemExit("DNS non conforme: " + str(sorted(ips)))
print("HEADLESS_DNS", sorted(ips), flush=True)
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
for ip in sorted(ips):
    for path in ("/health", "/info"):
        url = "http://" + ip + ":8080" + path
        with opener.open(url, timeout=3) as r:
            if r.status != 200 or r.geturl() != url:
                raise SystemExit("HTTP inattendu")
            d = json.load(r)
        if d.get("component") != "commandes" or (path == "/health" and d.get("status") != "ok") or (path == "/info" and (d.get("instance") != expected[ip] or d.get("version") != "1.0")):
            raise SystemExit("Identité/état inattendu: " + ip)
        print("DIRECT_HTTP=200", ip, path, flush=True)
print("HEADLESS_DIRECT_PASS", flush=True)
'''


def headless():
    uid = validate_service(service(HL), HL)
    expected = ready_pods('commandes', 3)
    cat = next(iter(ready_pods('catalogue', 1).values()))
    print('HEADLESS_SERVICE_UID', uid, 'PODS', json.dumps(expected), flush=True)
    print(k('-n', NS, 'exec', cat, '-c', 'catalogue', '--', 'python', '-c', HEADLESS_CODE, json.dumps(expected), timeout=70), end='')
    require(ready_pods('commandes', 3) == expected, 'Pods modifiés pendant le test')


def cleanup():
    observed = {name: validate_service(service(name), name) for name in (NP, HL)}
    for name, uid in observed.items():
        print(name, uid)
        require(input('UID relevé lors de la création de '+name+' : ').strip() == uid, 'UID non confirmé')
    require(input('Confirmer par SUPPRIMER SERVICES TP : ') == 'SUPPRIMER SERVICES TP', 'Confirmation refusée')
    for name, uid in observed.items():
        require(validate_service(service(name), name) == uid, 'Service modifié depuis contrôle')
        print(k('-n', NS, 'delete', 'svc', name, '--timeout=60s', timeout=70), end='', flush=True)
    print('SERVICES_TP_RETIRÉS — vérifier état initial et ordre métier séparément')


if __name__ == '__main__':
    try:
        require(len(sys.argv) == 2 and sys.argv[1] in ('start', 'nodeport', 'headless', 'cleanup'), 'Mode inconnu')
        {'start': start, 'nodeport': nodeport, 'headless': headless, 'cleanup': cleanup}[sys.argv[1]]()
    except (Exception, KeyboardInterrupt) as e:
        print('STOP:', e, file=sys.stderr)
        print('Ne pas relancer une mutation ; garder les sorties.', file=sys.stderr)
        sys.exit(1)
