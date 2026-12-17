"""Local test harness. Uses installed Chromium + Playwright for browser checks.
Emulates configured response headers; does not claim Vercel routing or TLS tests.
"""
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit, unquote
from urllib.request import urlopen, Request
from urllib.error import HTTPError
import threading, json, subprocess, mimetypes, os, sys, shutil

root=Path(__file__).resolve().parents[1]; dist=root/'dist'; config=json.loads((root/'vercel.json').read_text()); headers={x['key']:x['value'] for x in config['headers'][0]['headers']}
results=[]
blocker=None
def check(name,condition):
    results.append({'test':name,'pass':bool(condition)});print(('PASS ' if condition else 'FAIL ')+name,flush=True)
# Verify the build doesn't publish unexpected files in copied subtrees.
canaries=[root/'frontend/assets/qa-canary.txt',root/'frontend/scripts/qa-canary.js',root/'frontend/properties/qa-canary.html']
try:
    for p in canaries:
        if p.exists():raise RuntimeError('Canary already exists')
        p.write_text('TEST CANARY NOT FOR PUBLICATION')
    subprocess.run(['node','security/build.mjs'],cwd=root,check=True)
    for p in canaries:check('Build excludes '+p.name,not (dist/p.relative_to(root/'frontend')).exists())
finally:
    for p in canaries:p.unlink(missing_ok=True)
# Tamper detection in controlled test, restore even on failure.
asset=root/'frontend/assets/favicon.svg'; original=asset.read_bytes()
try:
    asset.write_bytes(original+b'\n<!-- test -->')
    run=subprocess.run(['node','security/build.mjs'],cwd=root,capture_output=True,text=True)
    check('Build rejects modified pinned asset',run.returncode!=0 and 'Asset hash mismatch' in run.stderr)
finally:asset.write_bytes(original)
subprocess.run(['node','security/build.mjs'],cwd=root,check=True)
allowed={p.relative_to(dist).as_posix():p for p in dist.rglob('*') if p.is_file()}
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_HEAD(self):self.serve(False)
    def do_GET(self):self.serve(True)
    def do_POST(self):self.send_response(405);self.end_headers()
    def end_headers(self):
        for k,v in headers.items():self.send_header(k,v)
        super().end_headers()
    def serve(self,body):
        path=unquote(urlsplit(self.path).path).lstrip('/') or 'index.html'
        p=allowed.get(path);self.send_response(200 if p else 404);p=p or allowed['404.html'];data=p.read_bytes();self.send_header('Content-Type',mimetypes.guess_type(p)[0] or 'application/octet-stream');self.send_header('Content-Length',str(len(data)));self.end_headers()
        if body:self.wfile.write(data)
server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}'
try:
    for path in ['/','/properties/skyline.html','/nonexistent']:
        try:r=urlopen(base+path)
        except HTTPError as e:r=e
        check('Local headers match config '+path,all(r.headers.get(k)==v for k,v in headers.items()))
    for path in ['/.env','/.git/config','/source/asset-manifest.json','/security/build.mjs','/reports/acceptance.md','/frontend/index.html','/data/properties.json','/api','/admin','/assets/qa-canary.txt','/scripts/qa-canary.js','/properties/qa-canary.html']:
        try:r=urlopen(base+path)
        except HTTPError as e:r=e
        check('Local output denies '+path,r.status==404)
    try:r=urlopen(Request(base+'/',data=b'test'))
    except HTTPError as e:r=e
    check('Local static server rejects POST',r.status==405)
    if '--http-only' in sys.argv:
        print('Browser tests explicitly skipped; run browser probes separately.')
        raise SystemExit(0 if all(r['pass'] for r in results) else 1)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True)
        for w,h in [(1440,900),(390,844)]:
            page=browser.new_page(viewport={'width':w,'height':h},reduced_motion='reduce' if w==390 else 'no-preference');errors=[];requests=[]
            page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda req:requests.append(req.url))
            page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
            page.goto(base+'/',wait_until='networkidle');page.evaluate('document.fonts.ready');
            page.locator('[data-inquiry]').first.click();page.locator('#form-next').click();page.locator('select[name=method]').select_option('phone' if w==390 else 'email');page.locator('#form-next').click();
            check(f'{w}: demo reaches review',page.locator('[data-step="2"]').is_visible());page.locator('[name=acknowledge]').check();page.locator('#form-next').click()
            check(f'{w}: form completion and clearing','Nothing was sent' in page.locator('#form-status').inner_text() and page.locator('#inquiry-review').text_content()=='');page.locator('#inquiry-dialog [data-close]').click()
            check(f'{w}: no browser errors during form flow',not errors);check(f'{w}: no external network requests',all(u.startswith(base+'/') or u.startswith('data:') for u in requests));check(f'{w}: no horizontal overflow',page.evaluate('document.documentElement.scrollWidth===document.documentElement.clientWidth'))
            page.goto(base+'/properties/skyline.html',wait_until='networkidle');page.locator('[data-gallery]').first.click();page.locator('#gallery-next').click();check(f'{w}: gallery works',page.locator('#gallery-dialog').is_visible() and 'kitchen' in page.locator('#gallery-image').get_attribute('src'));page.locator('#gallery-dialog [data-close]').click();check(f'{w}: no browser errors during gallery flow',not errors)
            page.close()
        page=browser.new_page();page.goto(base+'/?static');page.evaluate("window.__cspViolations=[]; document.addEventListener('securitypolicyviolation', e=>window.__cspViolations.push(e.violatedDirective)); const s=document.createElement('script');s.textContent='window.__inlineRan=true';document.body.append(s);")
        page.wait_for_timeout(200);check('CSP blocks inline script',page.evaluate('!window.__inlineRan && window.__cspViolations.some(x=>x.startsWith("script-src"))'))
        check('CSP blocks fetch even to same origin',page.evaluate("fetch('/credits.html').then(()=>false).catch(()=>true)"));
        # test that user-like string is handled as text in the existing review renderer; not a network exploit
        page.locator('[data-inquiry]').first.click();page.locator('#form-next').click();page.locator('[name=name]').evaluate("el=>el.value='<img src=x onerror=window.__xss=true>'");page.locator('#form-next').click();check('Review renders markup as text',page.locator('#inquiry-review').locator('img').count()==0 and '<img' in page.locator('#inquiry-review').inner_text() and not page.evaluate('!!window.__xss'))
        browser.close()
except Exception as exc:
    blocker=str(exc)
    print('INCOMPLETE: '+blocker)
finally:
    server.shutdown();(root/'security/independent-results.json').write_text(json.dumps({'checks':results,'browser_blocker':blocker,'complete':blocker is None and '--http-only' not in sys.argv, 'scope':'HTTP/build only' if '--http-only' in sys.argv else 'HTTP/build/browser'},indent=2));print(f'{sum(r["pass"] for r in results)}/{len(results)} passed')
sys.exit(0 if blocker is None and all(r['pass'] for r in results) else 1)
