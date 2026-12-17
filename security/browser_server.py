"""Audit-only loopback server; fixtures never enter production output."""
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import json,mimetypes,html
root=Path(__file__).resolve().parents[1]
headers=json.loads((root/'vercel.json').read_text())['headers'][0]['headers']
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  path=unquote(urlsplit(self.path).path).lstrip('/') or 'index.html'
  directory=root/'dist'
  xss=path=='__xss.html'
  baseline=path.startswith('__baseline/')
  if baseline:directory=root/'frontend';path=path.removeprefix('__baseline/') or 'index.html'
  if xss:path='index.html'
  if path.startswith('__audit/'):
   directory=root/'security/fixtures';path=path.removeprefix('__audit/')
  target=(directory/path).resolve()
  ok=target.is_relative_to(directory.resolve()) and target.is_file()
  self.send_response(200 if ok else 404)
  for h in headers:self.send_header(h['key'],h['value'])
  if not ok:target=root/'dist/404.html'
  data=target.read_bytes()
  if xss:
   payload='<img src=x onerror=window.__xss=true>'
   data=data.decode().replace('value="Demo Visitor"','value="'+html.escape(payload,quote=True)+'"').encode()
  self.send_header('Content-Type',mimetypes.guess_type(target)[0] or 'application/octet-stream');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def do_POST(self):self.send_response(405);self.end_headers()
ThreadingHTTPServer(('127.0.0.1',4180),Handler).serve_forever()
