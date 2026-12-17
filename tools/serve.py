"""Loopback-only local preview with security headers; no third-party runtime."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import argparse
import time,re
from urllib.parse import urlsplit
parser=argparse.ArgumentParser()
parser.add_argument('--port',type=int,default=4173)
parser.add_argument('--missing-images',action='store_true',help='QA only: respond 404 to image requests')
parser.add_argument('--delay-assets',type=float,default=0,help='QA only: delay each image/font response in seconds')
parser.add_argument('--no-js',action='store_true',help='QA only: omit script elements from served HTML')
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]/'frontend'
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(root),**kw)
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Cache-Control','no-cache')
        super().end_headers()
    def do_GET(self):
        path=urlsplit(self.path).path
        asset=path.lower().endswith(('.webp','.woff2','.jpg','.png'))
        if args.missing_images and path.lower().endswith(('.webp','.jpg','.png')):
            self.send_error(404,'Simulated missing image for QA')
            return
        if asset and args.delay_assets: time.sleep(min(10,max(0,args.delay_assets)))
        if args.no_js and (path.endswith('.html') or path.endswith('/')):
            target=Path(self.translate_path(path))
            if target.is_dir():target=target/'index.html'
            if target.is_file() and target.resolve().is_relative_to(root.resolve()):
                content=re.sub(r'<script\b[^>]*>.*?</script>','',target.read_text(encoding='utf-8'),flags=re.S).encode('utf-8')
                self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(content)));self.end_headers();self.wfile.write(content)
                return
        super().do_GET()
print(f'Local: http://127.0.0.1:{args.port}',flush=True)
ThreadingHTTPServer(('127.0.0.1',args.port),Handler).serve_forever()
