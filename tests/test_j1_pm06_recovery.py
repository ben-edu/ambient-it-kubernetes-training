"""Synthetic unit checks only; no kubectl/Docker/VM. Run from repository root.
RECOVERY_SOURCE may override the path for an isolated local copy.
"""
import contextlib
import copy
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

source=Path(os.environ.get('RECOVERY_SOURCE',str(Path(__file__).resolve().parents[1]/'labs/day-01/recovery/recover-one.py')))
spec=importlib.util.spec_from_file_location('recovery',source)
r=importlib.util.module_from_spec(spec); spec.loader.exec_module(r)

def ref(kind,uid):
    return {'controller':True,'kind':kind,'uid':uid}

def fixture(replacement=False):
    data={k:[] for k in ('deployments','replicasets','pods','services','endpointslices')}
    for i,(app,count) in enumerate((('catalogue',1),('commandes',3))):
        d,rid,sid='d-'+app,'rs-'+app,'svc-'+app
        names=['cat'] if app=='catalogue' else ['a','d' if replacement else 'b','c']
        data['deployments'].append({'metadata':{'name':app,'uid':d,'generation':1},'spec':{'replicas':count},'status':{'observedGeneration':1,**{k:count for k in ('replicas','updatedReplicas','readyReplicas','availableReplicas')}}})
        data['replicasets'].append({'metadata':{'uid':rid,'ownerReferences':[ref('Deployment',d)]},'spec':{'replicas':count}})
        data['services'].append({'metadata':{'name':app,'uid':sid},'spec':{'type':'ClusterIP','selector':{'app':app},'clusterIP':f'10.43.0.{i+10}'}})
        ep=[]
        for j,n in enumerate(names):
            u='uid-'+n; ip=f'10.42.{i}.{j+10}' if n!='d' else '10.42.1.99'
            data['pods'].append({'metadata':{'name':n,'uid':u,'labels':{'app':app},'ownerReferences':[ref('ReplicaSet',rid)]},'spec':{'nodeName':'node-'+str(j),'containers':[{'image':r.EXPECTED_IMAGES[app]}]},'status':{'phase':'Running','conditions':[{'type':'Ready','status':'True'}],'podIP':ip,'containerStatuses':[{'restartCount':0}]}})
            ep.append({'conditions':{'ready':True,'terminating':False},'targetRef':{'kind':'Pod','name':n,'uid':u},'addresses':[ip]})
        data['endpointslices'].append({'metadata':{'labels':{'kubernetes.io/service-name':app},'ownerReferences':[ref('Service',sid)]},'endpoints':ep})
    return data

class RecoveryChecks(unittest.TestCase):
    def setUp(self):
        r.mutation_attempted=False
        with patch.object(r,'items',side_effect=fixture().__getitem__): self.before=r.snapshot()
        with patch.object(r,'items',side_effect=fixture(True).__getitem__): self.after=r.snapshot()

    def test_replacement(self):
        self.assertEqual(r.compare(self.before,self.after,'b'),'d')

    def test_survivor_changed(self):
        a=copy.deepcopy(self.after); a['pods']['commandes']['a']['restarts']=1
        with self.assertRaises(RuntimeError): r.compare(self.before,a,'b')

    def test_old_uid_reused(self):
        a=copy.deepcopy(self.after); a['pods']['commandes']['d']['uid']='uid-b'
        with self.assertRaises(RuntimeError): r.compare(self.before,a,'b')

    def test_endpoint_missing(self):
        f=fixture(); f['endpointslices'][1]['endpoints'][0]['conditions']['ready']=False
        with patch.object(r,'items',side_effect=f.__getitem__),self.assertRaises(RuntimeError): r.snapshot()

    def test_owner_wrong(self):
        f=fixture(); f['pods'][1]['metadata']['ownerReferences'][0]['uid']='other'
        with patch.object(r,'items',side_effect=f.__getitem__),self.assertRaises(RuntimeError): r.snapshot()

    def test_wrong_target(self):
        with patch.object(r,'snapshot',return_value=self.before),patch.object(r,'command') as c,patch('builtins.input',return_value='cat'),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(RuntimeError): r.main()
        c.assert_not_called(); self.assertFalse(r.mutation_attempted)

    def test_wrong_confirmation(self):
        with patch.object(r,'snapshot',return_value=self.before),patch.object(r,'command') as c,patch('builtins.input',side_effect=['b','NON']),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(RuntimeError): r.main()
        c.assert_not_called(); self.assertFalse(r.mutation_attempted)

    def test_drift_before_delete(self):
        with patch.object(r,'snapshot',side_effect=[self.before,self.after]),patch.object(r,'command') as c,patch('builtins.input',side_effect=['b','SUPPRIMER b']),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(RuntimeError): r.main()
        c.assert_not_called(); self.assertFalse(r.mutation_attempted)

    def test_single_delete_then_check(self):
        out=io.StringIO()
        with patch.object(r,'snapshot',side_effect=[self.before,self.before,self.after]),patch.object(r,'command',return_value='mock\n') as c,patch('builtins.input',side_effect=['b','SUPPRIMER b']),contextlib.redirect_stdout(out): r.main()
        self.assertEqual(c.call_count,2)
        self.assertEqual(c.call_args_list[0].args,('delete','pod','b','--timeout=90s'))
        self.assertEqual(c.call_args_list[1].args,('rollout','status','deployment/commandes','--timeout=120s'))
        self.assertIn('CLASS_RECOVERY_OBJECTS_PASS',out.getvalue()); self.assertTrue(r.mutation_attempted)

    def test_delete_timeout_not_retried(self):
        with patch.object(r,'snapshot',return_value=self.before),patch.object(r,'command',side_effect=subprocess.TimeoutExpired('mock',100)) as c,patch('builtins.input',side_effect=['b','SUPPRIMER b']),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(subprocess.TimeoutExpired): r.main()
        self.assertEqual(c.call_count,1); self.assertTrue(r.mutation_attempted)

if __name__=='__main__': unittest.main(verbosity=2)
