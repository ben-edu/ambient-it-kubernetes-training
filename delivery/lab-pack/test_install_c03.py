import importlib.util, json, stat, tempfile, unittest, warnings, zipfile
from pathlib import Path
from unittest.mock import patch
import install_c03 as m

class PackTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.base=Path(self.tmp.name)
        self.files={f'labs/day-01/f{i:02}.py':f'# {i}\n'.encode() for i in range(18)}
        self.files['labs/day-02/extra.sh']=b'echo fixture\n'
        self.readme=b'fixture\n'
        self.initial=[{'path':p,'sha':m.blob(b)} for p,b in list(self.files.items())[:18]]
        self.manifest={'schema':1,'source_commit':m.SOURCE,'initial_files':self.initial,'files':[{'path':p,'size':len(b),'sha256':m.sha(b),'git_blob_sha1':m.blob(b)} for p,b in self.files.items()],'readme_sha256':m.sha(self.readme)}
    def archive(self,extra=(),override=None,duplicate=False):
        dest=self.base/'pack.zip'; entries=list(self.files.items())+[('MANIFEST.json',json.dumps(self.manifest).encode()),('README_FR.md',self.readme)]+list(extra)
        with zipfile.ZipFile(dest,'w') as z:
            for p,b in entries:
                i=zipfile.ZipInfo(p); i.create_system=3; i.external_attr=((stat.S_IFLNK if p=='labs/link' else stat.S_IFREG)|0o600)<<16
                z.writestr(i,override.get(p,b) if override else b)
            if duplicate:
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore'); z.writestr(i,b)
        return dest,m.sha(dest.read_bytes())
    def root(self):
        r=self.base/'cloudshop-lab'; r.mkdir()
        for e in self.initial:
            p=r/e['path']; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(self.files[e['path']])
        (r/'README.md').write_text('initial'); (r/'SOURCE_BLOBS.json').write_text(json.dumps(self.initial)); (r/'cache').mkdir()
        for n in m.CACHE: (r/'cache'/n).write_text(n)
        lock=[{'ref':f'image:{i}','id':'sha256:'+f'{i:064x}','architecture':'amd64'} for i in range(19)]
        (r/'cache/versions.lock.json').write_text(json.dumps(lock))
        pins={n:m.sha((r/'cache'/n).read_bytes()) for n in m.PINS}
        p=patch.object(m,'PINS',pins); p.start(); self.addCleanup(p.stop)
        return r
    def test_good_zip(self):
        p,h=self.archive(); self.assertEqual(m.verify_pack(p,h)[1],self.files)
    def test_bad_hash(self):
        p,h=self.archive(); self.assertRaises(ValueError,m.verify_pack,p,'0'*64)
    def test_bad_payload(self):
        p,h=self.archive(override={'labs/day-02/extra.sh':b'bad'}); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_path_escape(self):
        p,h=self.archive(extra=[('labs/../outside',b'x')]); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_symlink(self):
        p,h=self.archive(extra=[('labs/link',b'x')]); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_extra_file(self):
        p,h=self.archive(extra=[('labs/extra.txt',b'x')]); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_duplicate(self):
        p,h=self.archive(duplicate=True); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_wrong_revision(self):
        self.manifest['source_commit']='other'; p,h=self.archive(); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_bad_readme(self):
        p,h=self.archive(override={'README_FR.md':b'bad'}); self.assertRaises(ValueError,m.verify_pack,p,h)
    def test_golden_preserved(self):
        r=self.root(); before,lock=m.validate_initial(r,self.manifest); stage=self.base/'staged'
        after=m.stage_tree(r,stage,self.manifest,self.files,self.readme,before)
        self.assertEqual(m.inventory(r),before); self.assertEqual({p:after[p] for p in before},before); self.assertEqual((stage/'labs/day-02/extra.sh').read_bytes(),self.files['labs/day-02/extra.sh'])
    def test_initial_extra(self):
        r=self.root(); (r/'unknown').write_text('x'); self.assertRaises(ValueError,m.validate_initial,r,self.manifest)
    def test_initial_symlink(self):
        r=self.root(); (r/'link').symlink_to('/tmp'); self.assertRaises(ValueError,m.validate_initial,r,self.manifest)
    def test_initial_tamper(self):
        r=self.root(); (r/self.initial[0]['path']).write_text('changed'); self.assertRaises(ValueError,m.validate_initial,r,self.manifest)
    def test_cache_tamper(self):
        r=self.root(); (r/'cache/argocd-v3.6.3.yaml').write_text('changed'); self.assertRaises(ValueError,m.validate_initial,r,self.manifest)
    def test_collision(self):
        r=self.root(); before,_=m.validate_initial(r,self.manifest); self.files[self.initial[0]['path']]=b'changed'; self.assertRaises(ValueError,m.stage_tree,r,self.base/'staged',self.manifest,self.files,self.readme,before); self.assertEqual(m.inventory(r),before)
    def test_stage_exists(self):
        r=self.root(); before,_=m.validate_initial(r,self.manifest); stage=self.base/'staged'; stage.mkdir(); self.assertRaises(ValueError,m.stage_tree,r,stage,self.manifest,self.files,self.readme,before)
if __name__=='__main__': unittest.main(verbosity=2)
