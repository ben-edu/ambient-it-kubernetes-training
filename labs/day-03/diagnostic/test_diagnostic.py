"""Synthetic tests only. Run python3 test_diagnostic.py [diagnostic.py]."""
import contextlib, importlib.util, io, json, os, pathlib, shutil, subprocess, sys, tempfile, unittest
from unittest.mock import patch
SOURCE = pathlib.Path(sys.argv.pop(1) if len(sys.argv)>1 else pathlib.Path(__file__).with_name('diagnostic.py')).resolve()
spec=importlib.util.spec_from_file_location('diagnostic',SOURCE)
d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
M={'name':'test','uid':'u1'}
P={'metadata':{**M,'labels':{'app':'commandes'},'ownerReferences':[{'controller':True,'kind':'ReplicaSet','name':'r','uid':'r1'},{'controller':False,'name':'ignored'}]},'spec':{'nodeName':'agent','containers':[{'env':[{'value':'NOT_FOR_OUTPUT'}]}]},'status':{'phase':'Running','conditions':[{'type':'Ready','status':'True'}],'containerStatuses':[{'name':'app','restartCount':2}]}}
E={'metadata':{**M,'labels':{'kubernetes.io/service-name':'commandes'}},'endpoints':[{'addresses':['10.0.0.1'],'conditions':{'ready':False},'targetRef':{'kind':'Pod','name':'test','uid':'u1'}},{'addresses':['10.0.0.2']}]}
S={'metadata':M,'spec':{'type':'ClusterIP','selector':{'app':'commandes'},'ports':[{'port':80,'targetPort':8080,'protocol':'TCP'}]}}
V={'type':'Warning','reason':'BackOff','count':3,'involvedObject':{'kind':'Pod','name':'test'},'message':'NOT_FOR_OUTPUT','lastTimestamp':'2026-11-28T12:00:00Z'}
class DiagnosticTests(unittest.TestCase):
 def test_pod_ready_and_owner(self):
  p=d.pod(P); self.assertEqual(p['ready'],'True'); self.assertEqual(p['owners'],[{'kind':'ReplicaSet','name':'r','uid':'r1'}]); self.assertEqual(p['node'],'agent')
 def test_pod_filters_env(self): self.assertNotIn('NOT_FOR_OUTPUT',json.dumps(d.pod(P)))
 def test_pod_missing_status(self): self.assertEqual(d.pod({'metadata':M})['restarts'],[]); self.assertIsNone(d.pod({'metadata':M})['ready'])
 def test_service_fields(self): self.assertEqual(d.service(S)['selector'],{'app':'commandes'}); self.assertEqual(d.service(S)['ports'][0]['targetPort'],8080)
 def test_endpoint_false_and_unknown(self):
  e=d.endpoint(E); self.assertFalse(e['endpoints'][0]['ready']); self.assertIsNone(e['endpoints'][1]['ready']); self.assertEqual(e['endpoints'][0]['targetUID'],'u1')
 def test_event_filters_message(self): self.assertNotIn('NOT_FOR_OUTPUT',json.dumps(d.event(V))); self.assertEqual(d.event(V)['reason'],'BackOff')
 def test_event_missing_timestamp(self): self.assertIsNone(d.event({})['lastTimestamp'])
 def test_get_scope_timeout(self):
  with patch.object(d.subprocess,'check_output',return_value='{"items":[]}') as m:
   self.assertEqual(d.get('pods',d.NS),[]); self.assertEqual(m.call_args.args[0],['kubectl','--context',d.CTX,'--request-timeout=10s','-n','cloudshop','get','pods','-o','json']); self.assertEqual(m.call_args.kwargs['timeout'],15)
 def test_get_failure(self):
  with patch.object(d.subprocess,'check_output',side_effect=subprocess.CalledProcessError(1,'kubectl')):
   with self.assertRaises(subprocess.CalledProcessError): d.get('pods',d.NS)
 def test_inspect_mode(self):
  data={'nodes':[{'metadata':M,'status':{'nodeInfo':{'kubeletVersion':'v1.test','containerRuntimeVersion':'containerd://test'}}}],'deployments':[{'metadata':M,'spec':{'replicas':3}}],'pods':[P],'services':[S],'endpointslices':[E]}
  out=io.StringIO()
  with patch.object(d,'get',side_effect=lambda kind,ns=None:data[kind]),contextlib.redirect_stdout(out): d.main('inspect')
  self.assertIn('INSPECT_READ',out.getvalue()); self.assertNotIn('NOT_FOR_OUTPUT',out.getvalue()); self.assertIn('ENDPOINTSLICES',out.getvalue())
 def test_events_mode(self):
  out=io.StringIO()
  with patch.object(d,'get',side_effect=lambda kind,ns=None:[P] if kind=='pods' else [V]),contextlib.redirect_stdout(out): d.main('events')
  self.assertIn('EVENTS_READ',out.getvalue()); self.assertNotIn('NOT_FOR_OUTPUT',out.getvalue())
 def test_invalid_mode(self):
  with self.assertRaises(ValueError): d.main('unknown')
class WrapperTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); base=pathlib.Path(self.tmp.name)
  self.lab=base/'day-03/diagnostic'; self.lab.mkdir(parents=True)
  shutil.copy(SOURCE.with_suffix('.sh'),self.lab/'diagnostic.sh'); (self.lab/'diagnostic.py').write_text('import sys; print("MOCK_PY",sys.argv[1])\n')
  self.guard=base/'day-01/exposure/guard.sh'; self.guard.parent.mkdir(parents=True); self.guard.write_text('echo MOCK_GUARD\n')
  self.graf=base/'day-03/grafana/graf.sh'; self.graf.parent.mkdir(); self.graf.write_text('echo MOCK_GRAF "$1"\n')
  self.env=dict(os.environ,**{x:'dummy' for x in ('SESSION','VSESSION','SSESSION','DSESSION','LSESSION','MSESSION','TSESSION','GSESSION')})
 def runmode(self,mode): return subprocess.run(['bash',str(self.lab/'diagnostic.sh'),mode],env=self.env,text=True,capture_output=True,timeout=10)
 def test_wrapper_inspect(self):
  r=self.runmode('inspect'); self.assertEqual(r.returncode,0); self.assertIn('MOCK_GUARD',r.stdout); self.assertIn('MOCK_PY inspect',r.stdout); self.assertNotIn('MOCK_GRAF',r.stdout)
 def test_wrapper_events(self): self.assertIn('MOCK_PY events',self.runmode('events').stdout)
 def test_wrapper_final(self):
  r=self.runmode('final'); self.assertEqual(r.returncode,0); self.assertIn('MOCK_GRAF final',r.stdout); self.assertIn('J3_PM05_CHAIN_RETURNED',r.stdout)
 def test_wrapper_gate_failure(self):
  self.graf.write_text('exit 1\n'); r=self.runmode('final'); self.assertNotEqual(r.returncode,0); self.assertNotIn('J3_PM05_CHAIN_RETURNED',r.stdout)
 def test_wrapper_guard_failure(self):
  self.guard.write_text('exit 1\n'); r=self.runmode('inspect'); self.assertNotEqual(r.returncode,0); self.assertNotIn('MOCK_PY',r.stdout)
 def test_wrapper_missing_session(self):
  self.env.pop('GSESSION'); r=self.runmode('final'); self.assertNotEqual(r.returncode,0); self.assertNotIn('MOCK_GRAF',r.stdout)
 def test_wrapper_bad_mode(self): self.assertEqual(self.runmode('foo').returncode,2)
if __name__=='__main__': unittest.main()
