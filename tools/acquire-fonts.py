from pathlib import Path
import re, urllib.request
root=Path(__file__).resolve().parents[1]
css=(root/'source/originals/fonts/google-fonts.css').read_text()
for b in re.findall(r'/\* latin \*/(.*?})',css,re.S):
    name=re.search(r"font-family: '([^']+)",b)[1].lower().replace(' ','-')
    url=re.search(r'url\(([^)]+)',b)[1]
    data=urllib.request.urlopen(url).read()
    (root/'frontend/assets/fonts'/f'{name}.woff2').write_bytes(data)
    (root/'source/originals/fonts'/f'{name}.woff2').write_bytes(data)
for name in ['instrumentserif','intertight','geistmono']:
    (root/'source/originals/fonts'/f'{name}-OFL.txt').write_bytes(urllib.request.urlopen('https://raw.githubusercontent.com/google/fonts/main/ofl/'+name+'/OFL.txt').read())
print('Fonts and licenses saved')
