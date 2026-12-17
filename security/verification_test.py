"""Regression tests for build-time content encoding and publication boundary."""
from pathlib import Path
import tempfile,shutil,subprocess,json,hashlib,zipfile,re
root=Path(__file__).resolve().parents[1]
(root/'.tmp').mkdir(exist_ok=True)
checks=[]
def check(name,ok):
 checks.append({'test':name,'pass':bool(ok)})
 assert ok,name
with tempfile.TemporaryDirectory(dir=root/'.tmp',prefix='content-test-') as tmp:
 t=Path(tmp);shutil.copytree(root/'frontend',t/'frontend');(t/'tools').mkdir();shutil.copy2(root/'tools/build.py',t/'tools/build.py')
 data=t/'frontend/data/properties.json';records=json.loads(data.read_text())
 payload='<img src=x onerror=alert(1)>'
 for field in ['name','category','theme','focus','description']:records[0][field]=payload
 data.write_text(json.dumps(records));subprocess.run(['python','-B','tools/build.py'],cwd=t,check=True,capture_output=True)
 for name in ['index.html','properties/courtyard.html']:
  content=(t/'frontend'/name).read_text(encoding='utf-8')
  check('Encode property markup in '+name,payload not in content and '&lt;img' in content)
 records[0]['id']='../../outside';data.write_text(json.dumps(records))
 run=subprocess.run(['python','-B','tools/build.py'],cwd=t,capture_output=True)
 check('Reject unsafe property filename',run.returncode!=0 and not (t/'outside.html').exists())
manifest=json.loads((root/'security/asset-sha256.json').read_text())
for name,digest in manifest.items():check('Pinned asset '+name,hashlib.sha256((root/'dist'/name.replace('\\','/')).read_bytes()).hexdigest()==digest)
check('Audit fixtures absent',not any('__audit' in str(p) or p.name=='probes.js' for p in (root/'dist').rglob('*')))
check('No backend output',not any(p.name in ('api','functions','node_modules') for p in (root/'dist').rglob('*')))
(root/'security/verification-results.json').write_text(json.dumps(checks,indent=2))
print(f'{len(checks)} supplementary checks passed')
