#!/usr/bin/env python3
"""Pure selection and mocked ctr/audit tests. No Docker or Kubernetes."""
import copy, hashlib, sys, types
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

path=Path(sys.argv[1]); data=path.read_bytes()
assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()=='a7bcd79b2190c9d97127af5586b335f96edf7c2f'
m=types.ModuleType('import_future_pinned'); exec(compile(data,str(path),'exec'),m.__dict__)
lock=[{'ref':r,'architecture':'amd64','id':'sha256:'+'1'*64} for r in sorted(m.SKIP)+[f'example/image:{i}' for i in range(13)]]
def reject(fn,*args):
    try:fn(*args)
    except ValueError:return
    raise AssertionError('not rejected')
assert len(m.select(lock))==13
reject(m.select,lock[:-1]); reject(m.select,lock[:-1]+[lock[0]])
bad=copy.deepcopy(lock);bad[0]['architecture']='arm64';reject(m.select,bad)
assert m.canonical('postgres:17.12-bookworm')=='docker.io/library/postgres:17.12-bookworm'
assert m.canonical('rancher/k3s:v1.35.5-k3s1')=='docker.io/rancher/k3s:v1.35.5-k3s1'
assert m.canonical('ghcr.io/a/b:1')=='ghcr.io/a/b:1'
print('7/7 previous selection and canonical checks reproduced')
w=m.select(lock); expected={m.canonical(e['ref']):True for e in w}
with redirect_stdout(StringIO()):
    with patch.object(m,'node_refs',return_value={}):m.audit(w,'absent');reject(m.audit,w,'present')
    with patch.object(m,'node_refs',return_value=expected):m.audit(w,'present');reject(m.audit,w,'absent')
    with patch.object(m,'node_refs',return_value={**expected, next(iter(expected)):False}):reject(m.audit,w,'present')
    with patch.object(m,'run',return_value='REF TYPE DIGEST SIZE PLATFORMS LABELS\nexample/image:0 application/vnd.oci.image.manifest.v1+json sha256:x 10.1 MiB linux/amd64 label\n'):assert m.node_refs('server-0')=={'example/image:0':True}
    with patch.object(m,'run',return_value='REF TYPE DIGEST SIZE PLATFORMS LABELS\nexample/image:0 application/vnd.oci.image.manifest.v1+json sha256:x 10.1 MiB linux/arm64 label\n'):assert m.node_refs('server-0')=={'example/image:0':False}
    with patch.object(m,'run',return_value='REF TYPE DIGEST SIZE PLATFORMS LABELS\nexample/image:0 type sha256:x 10 linux/amd64\nexample/image:0 type sha256:x 10 linux/amd64\n'):reject(m.node_refs,'server-0')
print('8/8 additional mock audit and ctr parser checks; no Docker or Kubernetes')
