from pathlib import Path
import re,urllib.request
r=Path(__file__).resolve().parents[1]
p=r/'tools/build.py'
s=p.read_text(encoding='utf-8')
s=s.replace("'One photograph · Five moments'","'An apartment study · Five imagined moments'")
s=s.replace("{image('courtyard','One illustrative residential photograph, reframed through the living story')}","{image('skyline','Illustrative apartment living room from a documented coherent photographic collection')}")
s=s.replace("<div class=\"living-clock\"", "<p class=\"living-disclosure mono\">Editorial still sequence. Times are imagined, not capture times.</p><div class=\"living-clock\"")
s=s.replace("    page=header(base)+f", "    page=header(base)+f")
needle="    (OUT/'properties'/f'{p[\"id\"]}.html').write_text"
insertion='''    if p['id'] == 'skyline':
        extra=''.join(f'<button class="gallery-button" data-gallery data-src="../assets/images/{stem}-1920.webp" data-caption="Same documented apartment photographic series by Lukáš Parničan. Fictional property identity."><div class="photo landscape">{image(stem,alt,base)}</div><span class="caption">{alt} · Open photograph</span></button>' for stem,alt in [('skyline-kitchen','Apartment kitchen'),('skyline-bath','Apartment bathroom')])
        page=page.replace('<section class="section"><div class="chapter"><span>03 · Your perspective', '<section class="section dark"><div class="apartment-gallery">'+extra+'</div></section><section class="section"><div class="chapter"><span>03 · Your perspective')
        page=page.replace('One photograph, honestly presented','One coherent photographic collection').replace('One sourced image; no additional rooms implied.','A documented apartment photograph by Lukáš Parničan.').replace('A single-image gallery preserves architectural continuity. Additional views and floor plans would require a verified, coherent property collection.','Three photographs from the same documented apartment preserve architectural continuity. No floor plan or dimensions are implied.')
'''
if insertion not in s:s=s.replace(needle,insertion+needle)
p.write_text(s,encoding='utf-8')
css=r/'frontend/styles/main.css'
s=css.read_text()
s=s.replace("font-weight:100 900}","font-weight:400}")
s+='\n.living-disclosure{position:absolute;bottom:145px;left:20px;z-index:2;max-width:48ch;font-size:10px}.apartment-gallery{display:grid;grid-template-columns:1fr 1fr;gap:30px;padding-top:40px}.wordmark,.footer-word{font-family:Arial,sans-serif;font-weight:900}.footer-word{font-size:17vw}@media(max-width:700px){.living-disclosure{bottom:120px;left:18px;max-width:24ch;font-size:9px}.apartment-gallery{grid-template-columns:1fr}}\n'
css.write_text(s)
print('Integrated coherent apartment gallery and living sequence.')
