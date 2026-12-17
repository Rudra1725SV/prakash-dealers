from pathlib import Path
import json,shutil,html,re,urllib.request
from PIL import Image
root=Path(__file__).resolve().parents[1]
out=root/'frontend'
manifest=json.loads((root/'source/asset-manifest.json').read_text(encoding='utf-8'))
# Match image-loading declarations to actual placement. Small material crops need no 2MB texture.
for a in manifest:
    if a['id']=='material':
        for v in a['variants']:
            p=root/v['path'];im=Image.open(p);im.save(p,quality=65,method=6);v['bytes']=p.stat().st_size
    if a['id'].startswith('skyline'):a['section']='collection, detail, coherent living sequence'
(root/'source/asset-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
licenses=['# Asset licenses and provenance','', 'Reviewed 2026-11-29. All distributed photographs are genuine photography under the Unsplash License: https://unsplash.com/license. Commercial and noncommercial copyright use is permitted; attribution is appreciated, not mandatory. Images may not be sold unmodified or compiled into a competing image service. Third-party rights and release limitations are recorded individually in asset-manifest.json. No ownership, endorsement or property listing is implied.','', '## Photographs','']
rows=[]
for a in manifest:
    licenses.append(f'- **{a["id"]}** — {a["creator"]}: {a["sourceUrl"]}. Source, download date, original resolution, variants, focal points and modifications: asset-manifest.json.')
    rows.append(f'<li><a href="{html.escape(a["sourceUrl"])}" rel="noreferrer">{html.escape(a["creator"])} · {html.escape(a["id"])}</a></li>')
licenses+=['','## Fonts','','Instrument Serif, Inter Tight and Geist Mono: SIL Open Font License 1.1. Downloaded from Google Fonts; copyright notices and full licenses in source/originals/fonts/*-OFL.txt and distributed with frontend/assets/fonts. Files are unmodified Latin WOFF2 subsets from Google Fonts. No font files were copied from the reference site.','','## Tooling','','Python standard library: PSF License; Pillow: HPND license (tooling only). Website runtime has no third-party JavaScript dependencies.']
for p in (root/'source/originals/fonts').glob('*-OFL.txt'):shutil.copy2(p,out/'assets/fonts'/p.name)
(root/'source/asset-licenses.md').write_text('\n'.join(licenses),encoding='utf-8')
# Credits has no modal dependencies and no JavaScript requirement.
credit='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Credits & privacy · Prakash Dealers</title><link rel="stylesheet" href="styles/main.css"></head><body><main class="section" id="main"><div class="chapter"><a href="index.html">Prakash Dealers</a><span>Credits & privacy</span></div><div class="section-head"><h1>Every image has<br>a point of origin.</h1></div><p>This is a fictional architectural portfolio. All properties are illustrative, with no ownership, representation, availability or endorsement implied.</p><div class="split"><div><h2>Photography.</h2><p>These photographs are used under the <a class="text-link" href="https://unsplash.com/license">Unsplash License</a>. The fictional property names are unrelated to the photographers’ original subjects.</p></div><div><ul class="journey">'''+''.join(rows)+'''</ul></div></div><div class="split"><div><h2>Type & privacy.</h2></div><div><p>Instrument Serif, Inter Tight and Geist Mono are self-hosted under the SIL Open Font License. Their license files are included with this site.</p><p>No analytics, tracking cookies, customer-data storage or external inquiry service is used. The demonstration form does not send information. Your details are cleared when you close or complete it.</p><p>External credit links leave this local site. Their destinations have their own privacy practices.</p><a class="text-link" href="index.html">Return to the collection</a></div></div></main></body></html>'''
(out/'credits.html').write_text(credit,encoding='utf-8')
print('Credits, licenses and asset manifest finalized.')
